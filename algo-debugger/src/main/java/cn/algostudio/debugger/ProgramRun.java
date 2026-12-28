package cn.algostudio.debugger;

import cn.algostudio.core.Language;
import java.util.Optional;
import java.util.function.Consumer;

/** Blocking runner shared by exercises and the laboratory. */
interface ProgramRun extends AutoCloseable {
    static ProgramRun create(Language language, Consumer<String> progress) {
        return switch (language) {
            case JAVA -> new JvmRun(JvmRun.NORMAL, progress);
            case CPP -> new CppRun(JvmRun.NORMAL, progress);
            case PYTHON -> new PythonRun(JvmRun.NORMAL, progress);
        };
    }

    JvmRun.Outcome execute(String source, String input);
    void cancel();
    String currentOutput();
    Optional<ProcessHandle> childHandle();
    @Override void close();
}
