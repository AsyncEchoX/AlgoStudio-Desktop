package cn.algostudio.debugger;

import java.util.Optional;
import java.util.Set;

/** Only immutable snapshot data and stepping requests cross the JavaFX boundary. */
interface ProgramDebug extends AutoCloseable {
    JvmRun.Outcome run(String code, String input, boolean enterMain);
    void setBreakpoints(Set<Integer> lines);
    boolean command(DebugSession.Command command);
    void cancel();
    String currentOutput();
    Optional<ProcessHandle> childHandle();
    @Override void close();
}
