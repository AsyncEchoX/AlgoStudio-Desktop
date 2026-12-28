package cn.algostudio.debugger;

import cn.algostudio.core.Language;
import java.util.concurrent.atomic.AtomicBoolean;

/** Every writing exercise case starts in a fresh process. Compiled Java/C++ can be reused. */
public final class Judge implements AutoCloseable {
    public record Result(boolean ok, String stdout, String message) {}
    private final ProgramRun job;
    private final AtomicBoolean closed = new AtomicBoolean();
    private final Object running = new Object();

    public Judge() { this(Language.JAVA); }
    public Judge(boolean cpp) { this(Language.of(cpp)); }
    public Judge(Language language) { job = ProgramRun.create(language, ignored -> {}); }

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
