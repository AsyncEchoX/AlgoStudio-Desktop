package cn.algostudio.debugger;

import java.io.IOException;
import java.time.Duration;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicBoolean;
import java.util.function.Consumer;

import static cn.algostudio.debugger.DebugSnapshot.Cause;

/** GDB starts this session's freshly compiled executable. No external targets, attach or remote transport. */
final class CppSession implements ProgramDebug {
    private final Consumer<String> progress;
    private final Consumer<DebugSnapshot> paused;
    private final Duration pauseBudget;
    private final CppRun job;
    private final Map<Integer,Integer> placed = new HashMap<>();
    private final ArrayBlockingQueue<DebugSession.Command> commands = new ArrayBlockingQueue<>(1);
    private final AtomicBoolean suspended = new AtomicBoolean();
    private volatile Set<Integer> requested = Set.of();
    private GdbMi mi;

    CppSession(Consumer<String> progress, Consumer<DebugSnapshot> paused) {
        this(progress, paused, JvmRun.PAUSED);
    }

    CppSession(Consumer<String> progress, Consumer<DebugSnapshot> paused, Duration pauseBudget) {
        this.progress = progress;
        this.paused = paused;
        this.pauseBudget = pauseBudget;
        job = new CppRun(JvmRun.DEBUG, progress);
    }

    @Override public void setBreakpoints(Set<Integer> lines) { requested = Set.copyOf(lines); }
    @Override public boolean command(DebugSession.Command command) {
        return suspended.compareAndSet(true, false) && commands.offer(command);
    }
    @Override public String currentOutput() { return job.currentOutput(); }
    @Override public Optional<ProcessHandle> childHandle() { return job.childHandle(); }
    @Override public void cancel() { job.cancel(); }
    @Override public void close() { cancel(); }

    @Override public JvmRun.Outcome run(String code, String input, boolean enterMain) {
        try {
            var error = job.compile(code, input, true);
            if (error != null) return error;
            progress.accept("正在启动本地 GDB");
            try (var session = new GdbMi(job.startDebugger(input))) {
                mi = session;
                mi.command("-gdb-set confirm off");
                mi.command("-gdb-set pagination off");
                mi.command("-gdb-set style enabled off");
                mi.command("-gdb-set width 0");
                mi.command("-gdb-set auto-load off");
                mi.command("-gdb-set auto-solib-add off");
                mi.command("-gdb-set may-call-functions off");
                mi.command("-gdb-set print elements 96");
                mi.command("-file-exec-and-symbols student.exe");
                mi.console("source studio.py");
                mi.console("skip -gfi */include/*");
                mi.console("skip -rfu ^(std::|__gnu_cxx::|__cxxabiv1::)");
                syncBreakpoints();
                return loop(enterMain || placed.isEmpty());
            }
        } catch (InterruptedException interrupted) {
            job.cancel();
            Thread.currentThread().interrupt();
            return JvmRun.Outcome.error("C++ 调试已终止。");
        } catch (Exception failed) {
            if (job.cancelled()) return job.outcome(-1);
            return new JvmRun.Outcome(false, job.stdout(), job.stderr(),
                    "C++ 调试失败  " + Objects.toString(failed.getMessage(), failed.getClass().getSimpleName()), 0, 0);
        } finally {
            suspended.set(false);
            job.close();
        }
    }

    private JvmRun.Outcome loop(boolean entry) throws IOException, InterruptedException {
        int count = 0;
        String command = entry ? "-exec-run --start" : "-exec-run";
        progress.accept(entry ? "等待进入 main" : "正在运行至断点");
        job.renew(JvmRun.DEBUG);
        while (!job.cancelled()) {
            var stop = mi.execute(command);
            String reason = stop.field("reason");
            if (reason.startsWith("exited")) {
                job.drain();
                int exit = reason.equals("exited-normally") ? 0 : -1;
                try { exit = Integer.decode(stop.field("exit-code")); } catch (NumberFormatException ignored) { }
                var result = job.outcome(exit);
                if (count == 0 && result.ok() && !requested.isEmpty())
                    return new JvmRun.Outcome(true, result.stdout(), result.stderr(), "运行完成，没有命中断点。", 0, 0);
                return result;
            }
            boolean signal = reason.equals("signal-received");
            boolean inSource = source(stop.field("file")) || source(stop.field("fullname"));
            // GDB may stop at an earlier instruction on a marked source line before reaching
            // the exact machine address chosen by break-insert. Honour the recorded source line.
            boolean hit = reason.equals("breakpoint-hit") && placed.containsValue(stop.number("bkptno"))
                    || inSource && requested.contains(stop.number("line"));
            if (!inSource && !signal && !hit) {
                // A compiler-generated frame or a standard-library header can still appear after
                // stepping. No fabricated source line is ever substituted for such a stop.
                command = stop.field("file").isEmpty() ? "-exec-continue" : "-exec-finish";
                continue;
            }
            Cause cause = signal ? Cause.EXCEPTION : hit ? Cause.BREAKPOINT :
                    entry && count == 0 ? Cause.ENTRY : Cause.STEP;
            String label = switch (cause) {
                case ENTRY -> "进入 main";
                case BREAKPOINT -> "命中断点";
                case STEP -> "单步暂停";
                case EXCEPTION -> "程序信号 " + stop.field("signal-name");
            };
            var snapshot = new SnapshotPacket(mi.inspect()).read(count + 1, cause, label, job);
            if (snapshot.frames().isEmpty()) {
                if (signal) return new JvmRun.Outcome(false, job.stdout(), job.stderr(), label, 0, 0);
                command = "-exec-continue";
                continue;
            }
            if (job.cancelled()) break;
            count++;
            job.renew(pauseBudget);
            suspended.set(true);
            paused.accept(snapshot);
            DebugSession.Command action;
            while ((action = commands.poll(100,TimeUnit.MILLISECONDS)) == null) {
                if (job.cancelled() || childHandle().filter(ProcessHandle::isAlive).isEmpty()) return job.outcome(-1);
            }
            job.renew(JvmRun.DEBUG);
            syncBreakpoints();
            command = switch (action) {
                case INTO -> "-exec-step";
                case OVER -> "-exec-next";
                case OUT -> snapshot.frames().size() > 1 ? "-exec-finish" : "-exec-continue";
                case CONTINUE -> "-exec-continue";
            };
            progress.accept("运行中");
        }
        return job.outcome(-1);
    }

    private static boolean source(String filename) {
        return "main.cpp".equals(filename) || filename.replace('\\','/').endsWith("/main.cpp");
    }

    private void syncBreakpoints() throws IOException {
        var lines = requested;
        for (int removed : new ArrayList<>(placed.keySet())) {
            if (lines.contains(removed)) continue;
            mi.command("-break-delete " + placed.remove(removed));
        }
        for (int line : new TreeSet<>(lines)) {
            if (line <= 0 || placed.containsKey(line)) continue;
            try {
                var result = mi.command("-break-insert main.cpp:" + line);
                int id = result.number("number");
                if (id > 0) placed.put(line, id);
            } catch (IOException e) {
                if (job.cancelled() || childHandle().filter(ProcessHandle::isAlive).isEmpty()) throw e;
                progress.accept("第 " + line + " 行无可用断点位置");
            }
        }
    }
}
