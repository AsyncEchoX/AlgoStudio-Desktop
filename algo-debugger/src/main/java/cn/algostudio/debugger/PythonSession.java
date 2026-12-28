package cn.algostudio.debugger;

import java.io.*;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicBoolean;
import java.util.function.Consumer;

import static cn.algostudio.debugger.DebugSnapshot.Cause;

/** Only our child process is traced. Control uses private pipes, never a listening socket. */
final class PythonSession implements ProgramDebug {
    private final Consumer<String> progress;
    private final Consumer<DebugSnapshot> paused;
    private final Duration pauseBudget;
    private final PythonRun job;
    private final ArrayBlockingQueue<DebugSession.Command> commands = new ArrayBlockingQueue<>(1);
    private final AtomicBoolean suspended = new AtomicBoolean();
    private volatile Set<Integer> requested = Set.of();

    PythonSession(Consumer<String> progress, Consumer<DebugSnapshot> paused) {
        this(progress, paused, JvmRun.PAUSED);
    }

    PythonSession(Consumer<String> progress, Consumer<DebugSnapshot> paused, Duration pauseBudget) {
        this.progress = progress;
        this.paused = paused;
        this.pauseBudget = pauseBudget;
        job = new PythonRun(JvmRun.DEBUG, progress);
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
            var error = job.prepare(code, input, true);
            if (error != null) return error;
            progress.accept("正在启动 Python 主线程调试");
            Process interpreter = job.startDebugger(input);
            try (var events = new DataInputStream(new BufferedInputStream(interpreter.getInputStream()));
                 var requests = interpreter.getOutputStream()) {
                return loop(interpreter, events, requests, enterMain || requested.isEmpty());
            }
        } catch (InterruptedException interrupted) {
            cancel();
            Thread.currentThread().interrupt();
            return JvmRun.Outcome.error("Python 调试已终止。");
        } catch (Exception failure) {
            if (job.cancelled()) return job.outcome(-1);
            job.drain();
            return new JvmRun.Outcome(false, job.stdout(), job.stderr(),
                    "Python 调试失败  " + Objects.toString(failure.getMessage(), failure.getClass().getSimpleName()), 0, 0);
        } finally {
            suspended.set(false);
            job.close();
        }
    }

    private JvmRun.Outcome loop(Process interpreter, DataInputStream events, OutputStream requests, boolean entry)
            throws IOException, InterruptedException {
        int count = 0;
        progress.accept(entry ? "等待进入 Python 脚本" : "正在运行至断点");
        send(requests, entry ? "ENTRY" : "CONTINUE");
        while (!job.cancelled()) {
            int event = events.read();
            if (event < 0) {
                var result = job.finishDebug(interpreter);
                if (count == 0 && result.ok() && !requested.isEmpty())
                    return new JvmRun.Outcome(true, result.stdout(), result.stderr(), "运行完成，没有命中断点。", 0, 0);
                return result;
            }
            Cause cause = switch (event) {
                case 'E' -> Cause.ENTRY;
                case 'B' -> Cause.BREAKPOINT;
                case 'S' -> Cause.STEP;
                case 'X' -> Cause.EXCEPTION;
                default -> throw new IOException("Python 调试事件格式有误。");
            };
            String reason = switch (cause) {
                case ENTRY -> "进入脚本";
                case BREAKPOINT -> "命中断点";
                case STEP -> "单步暂停";
                case EXCEPTION -> "未捕获 " + new String(field(events, 1024), StandardCharsets.UTF_8);
            };
            var snapshot = new SnapshotPacket(field(events, 4 * 1024 * 1024)).read(++count, cause, reason, job);
            if (snapshot.frames().isEmpty() || snapshot.line() <= 0) throw new IOException("调试事件缺少源码位置。");
            if (job.cancelled()) break;
            job.renew(pauseBudget);
            suspended.set(true);
            paused.accept(snapshot);
            DebugSession.Command action;
            while ((action = commands.poll(100, TimeUnit.MILLISECONDS)) == null) {
                if (job.cancelled() || !interpreter.isAlive()) return job.outcome(-1);
            }
            job.renew(JvmRun.DEBUG);
            send(requests, action.name());
            progress.accept("运行中");
        }
        return job.outcome(-1);
    }

    private void send(OutputStream stream, String command) throws IOException {
        var text = new StringBuilder(command);
        for (int line : requested) if (line > 0) text.append(' ').append(line);
        stream.write(text.append('\n').toString().getBytes(StandardCharsets.US_ASCII));
        stream.flush();
    }

    private static byte[] field(DataInputStream in, int maximum) throws IOException {
        int length = in.readInt();
        if (length < 0 || length > maximum) throw new IOException("Python 调试快照数据越界。");
        byte[] data = new byte[length];
        in.readFully(data);
        return data;
    }
}
