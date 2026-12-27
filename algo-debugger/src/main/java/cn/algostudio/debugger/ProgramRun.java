package cn.algostudio.debugger;

import java.util.Optional;

/** Blocking runner shared by exercises and the laboratory. */
interface ProgramRun extends AutoCloseable {
    JvmRun.Outcome execute(String source, String input);
    void cancel();
    String currentOutput();
    Optional<ProcessHandle> childHandle();
    @Override void close();
}
