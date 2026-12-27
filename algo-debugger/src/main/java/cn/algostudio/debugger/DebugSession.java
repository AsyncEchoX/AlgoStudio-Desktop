package cn.algostudio.debugger;

import com.sun.jdi.*;
import com.sun.jdi.connect.ListeningConnector;
import com.sun.jdi.event.*;
import com.sun.jdi.request.*;

import java.time.Duration;
import java.util.*;
import java.util.concurrent.ArrayBlockingQueue;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicBoolean;
import java.util.function.Consumer;

/**
 * One actual debug session. Only the worker thread accesses JDI mirrors. The JavaFX thread sends
 * immutable breakpoint sets and commands. The listener socket is local and exists only for attach.
 */
final class DebugSession implements ProgramDebug {
    enum Command { INTO, OVER, OUT, CONTINUE }
    private final Consumer<DebugSnapshot> paused;
    private final Consumer<String> status;
    private final ArrayBlockingQueue<Command> commands = new ArrayBlockingQueue<>(1);
    private final AtomicBoolean suspended = new AtomicBoolean();
    private final JvmRun job;
    private final Duration pauseBudget;
    private volatile Set<Integer> lines = Set.of();
    private volatile String address;
    private final Map<String, ReferenceType> prepared = new LinkedHashMap<>();
    private final Map<Integer, List<BreakpointRequest>> breakpoints = new TreeMap<>();
    private Set<Integer> installed = Set.of();
    private boolean initialStop;
    private JvmRun.Compilation source;
    private VirtualMachine vm;
    private EventRequestManager requests;
    private int sequence;

    DebugSession(Consumer<String> progress, Consumer<DebugSnapshot> onPause) {
        this(progress, onPause, JvmRun.PAUSED);
    }

    DebugSession(Consumer<String> progress, Consumer<DebugSnapshot> onPause, Duration pauseBudget) {
        status = progress;
        paused = onPause;
        this.pauseBudget = pauseBudget;
        job = new JvmRun(JvmRun.DEBUG, progress);
    }

    @Override public void setBreakpoints(Set<Integer> requested) { lines = Set.copyOf(requested); }
    String address() { return address; }
    boolean isPaused() { return suspended.get(); }
    @Override public boolean command(Command action) {
        return suspended.compareAndSet(true, false) && commands.offer(action);
    }
    @Override public void cancel() { job.cancel(); }
    boolean isAlive() { return job.alive(); }
    @Override public String currentOutput() { return job.currentOutput(); }
    @Override public Optional<ProcessHandle> childHandle() { return job.childHandle(); }

    JvmRun.Outcome run(String code, String input) {
        return run(code, input, false);
    }

    @Override public JvmRun.Outcome run(String code, String input, boolean enterMain) {
        try {
            source = job.compile(code, input);
            if (source.error() != null) return source.error();
            if (job.cancelled()) return JvmRun.Outcome.error(job.reason());
            initialStop = enterMain || lines.isEmpty();
            connect(input);
            requests = vm.eventRequestManager();
            for (String binaryName : source.classes()) {
                ClassPrepareRequest request = requests.createClassPrepareRequest();
                request.addClassFilter(binaryName);
                request.setSuspendPolicy(EventRequest.SUSPEND_ALL);
                request.enable();
            }
            ExceptionRequest uncaught = requests.createExceptionRequest(null, false, true);
            uncaught.setSuspendPolicy(EventRequest.SUSPEND_ALL);
            uncaught.enable();
            status.accept(initialStop ? "等待进入 main" : "正在运行至断点");
            try {
                eventLoop();
            } catch (VMDisconnectedException finished) {
                // A normal VM exit can disconnect before a VMDeathEvent is dequeued.
            }
            JvmRun.Outcome result = job.finish();
            if (result.ok() && sequence == 0 && !lines.isEmpty())
                return new JvmRun.Outcome(true, result.stdout(), result.stderr(),
                        "运行完成，没有命中断点。请把断点设在会执行的语句上。", 0, 0);
            return result;
        } catch (InterruptedException interrupted) {
            job.cancel();
            Thread.currentThread().interrupt();
            return JvmRun.Outcome.error("调试已中止。");
        } catch (Exception | LinkageError failure) {
            String reason = job.cancelled() ? job.reason() : "调试失败  " + failure.getClass().getSimpleName()
                    + "  " + Objects.toString(failure.getMessage(), "");
            String errors = job.stderr();
            job.cancel();
            return new JvmRun.Outcome(false, job.stdout(), errors, reason, 0, 0);
        } finally {
            suspended.set(false);
            if (vm != null) {
                try { vm.dispose(); } catch (RuntimeException ignored) { }
            }
            job.close();
        }
    }

    private void connect(String input) throws Exception {
        ListeningConnector listener = Bootstrap.virtualMachineManager().listeningConnectors().stream()
                .filter(c -> c.name().equals("com.sun.jdi.SocketListen"))
                .findFirst().orElseThrow(() -> new IllegalStateException("当前运行环境缺少 JDI SocketListen。"));
        var arguments = listener.defaultArguments();
        arguments.get("localAddress").setValue("127.0.0.1");
        arguments.get("port").setValue("0");
        arguments.get("timeout").setValue("5000");
        String bound = listener.startListening(arguments);
        try {
            int port = Integer.parseInt(bound.substring(bound.lastIndexOf(':') + 1));
            if (port < 1 || port > 65535) throw new IllegalStateException("无效本地调试端口。");
            address = "127.0.0.1:" + port;
            job.launch(input, address);
            vm = listener.accept(arguments);
        } finally {
            listener.stopListening(arguments);
        }
    }

    private void eventLoop() throws Exception {
        while (!job.cancelled()) {
            if (!installed.equals(lines)) syncBreakpoints();
            EventSet set = vm.eventQueue().remove(100);
            if (set == null) {
                if (!job.alive()) return;
                continue;
            }
            ThreadReference target = null;
            DebugSnapshot.Cause cause = DebugSnapshot.Cause.STEP;
            String reason = "";
            boolean ended = false;
            for (Event event : set) {
                if (event instanceof ClassPrepareEvent ready) {
                    ReferenceType type = ready.referenceType();
                    prepared.put(type.name(), type);
                    for (int line : installed) install(type, line);
                    if (initialStop && source.main().equals(type.name())) {
                        for (Method main : type.methodsByName("main", "([Ljava/lang/String;)V")) {
                            if (main.location() == null) continue;
                            var entry = requests.createBreakpointRequest(main.location());
                            entry.addCountFilter(1);
                            entry.putProperty("entry", Boolean.TRUE);
                            entry.setSuspendPolicy(EventRequest.SUSPEND_ALL);
                            entry.enable();
                        }
                        initialStop = false;
                    }
                } else if (event instanceof BreakpointEvent bp && cause != DebugSnapshot.Cause.EXCEPTION) {
                    // A one-shot main entry, a step and a user breakpoint can share one EventSet.
                    // The user breakpoint must win independently of JDI event enumeration order.
                    if (bp.request().getProperty("entry") == null) {
                        target = bp.thread();
                        cause = DebugSnapshot.Cause.BREAKPOINT;
                        reason = "命中断点";
                    } else if (cause != DebugSnapshot.Cause.BREAKPOINT) {
                        target = bp.thread();
                        cause = DebugSnapshot.Cause.ENTRY;
                        reason = "进入 main";
                    }
                } else if (event instanceof StepEvent step && target == null) {
                    target = step.thread();
                    reason = "单步暂停";
                } else if (event instanceof ExceptionEvent failure) {
                    target = failure.thread();
                    cause = DebugSnapshot.Cause.EXCEPTION;
                    reason = "未捕获异常 " + DebugSnapshot.simpleType(failure.exception().referenceType().name());
                } else if (event instanceof VMDeathEvent || event instanceof VMDisconnectEvent) ended = true;
            }
            if (ended) return;
            if (target != null) {
                var old = new ArrayList<>(requests.stepRequests());
                if (!old.isEmpty()) requests.deleteEventRequests(old);
                var snapshot = new SnapshotReader().read(sequence + 1, cause, reason, target, source.classes(), job);
                if (!snapshot.frames().isEmpty()) {
                    sequence++;
                    job.renew(pauseBudget);
                    suspended.set(true);
                    paused.accept(snapshot);
                    Command command;
                    while ((command = commands.poll(100, TimeUnit.MILLISECONDS)) == null) {
                        if (job.cancelled() || !job.alive()) return;
                    }
                    syncBreakpoints();
                    if (command != Command.CONTINUE) step(target, command);
                    job.renew(JvmRun.DEBUG);
                    status.accept("运行中");
                }
            }
            set.resume();
        }
    }

    private void step(ThreadReference target, Command command) {
        int depth = switch (command) {
            case INTO -> StepRequest.STEP_INTO;
            case OVER -> StepRequest.STEP_OVER;
            case OUT -> StepRequest.STEP_OUT;
            case CONTINUE -> throw new IllegalArgumentException("继续执行不需要单步请求。");
        };
        var step = requests.createStepRequest(target, StepRequest.STEP_LINE, depth);
        for (String skip : List.of("java.*", "javax.*", "jdk.*", "sun.*", "com.sun.*"))
            step.addClassExclusionFilter(skip);
        step.addCountFilter(1);
        step.setSuspendPolicy(EventRequest.SUSPEND_ALL);
        step.enable();
    }

    private void syncBreakpoints() {
        Set<Integer> wanted = lines;
        if (wanted.equals(installed)) return;
        for (int old : installed) {
            if (wanted.contains(old)) continue;
            var discard = breakpoints.remove(old);
            if (discard != null && !discard.isEmpty()) requests.deleteEventRequests(discard);
        }
        for (int line : wanted) {
            if (installed.contains(line)) continue;
            for (var type : prepared.values()) install(type, line);
        }
        installed = wanted;
    }

    private void install(ReferenceType type, int line) {
        if (line < 1) return;
        try {
            Set<Method> methods = new HashSet<>();
            for (Location location : type.locationsOfLine(line)) {
                // The same loop condition can have multiple bytecode locations on one source line.
                if (!methods.add(location.method())) continue;
                BreakpointRequest request = requests.createBreakpointRequest(location);
                request.setSuspendPolicy(EventRequest.SUSPEND_ALL);
                request.enable();
                breakpoints.computeIfAbsent(line, ignored -> new ArrayList<>()).add(request);
            }
        } catch (AbsentInformationException ignored) {
            // An interface or an empty class can have no line table at all.
        }
    }

    @Override public void close() { cancel(); }
}
