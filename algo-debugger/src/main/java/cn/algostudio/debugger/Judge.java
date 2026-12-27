package cn.algostudio.debugger;

import java.util.concurrent.atomic.AtomicBoolean;

/** Blocking trusted-code runner for writing exercises. Each run starts a fresh VM, reusing identical compiled classes. */
public final class Judge implements AutoCloseable {
    public record Result(boolean ok, String stdout, String message) {}
    private final ProgramRun job;
    private final AtomicBoolean closed = new AtomicBoolean();
    private final Object running = new Object();

    public Judge() { this(false); }
    public Judge(boolean cpp) { job = cpp ? new CppRun() : new JvmRun(); }

    public Result run(String source, String stdin) {
        synchronized (running) {
            if (closed.get()) return new Result(false, "", "评测已停止。");
            try {
                var result = job.execute(source, stdin);
                return new Result(result.ok(), result.stdout(), result.details());
            } finally {
                if (closed.get()) job.close();
            }
        }
    }

    /** Safe when called by the UI while another thread is blocked in run(). */
    @Override public void close() {
        if (!closed.compareAndSet(false, true)) return;
        job.cancel();
        Thread.startVirtualThread(() -> {
            synchronized (running) { job.close(); }
        });
    }
}
