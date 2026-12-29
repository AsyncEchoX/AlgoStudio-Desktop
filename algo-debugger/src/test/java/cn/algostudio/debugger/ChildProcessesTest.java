package cn.algostudio.debugger;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

import java.io.File;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.concurrent.TimeUnit;

import static org.junit.jupiter.api.Assertions.*;

class ChildProcessesTest {
    private static Path javaLauncher() {
        return Path.of(System.getProperty("java.home"),"bin",File.separatorChar == '\\' ? "java.exe" : "java");
    }

    /** Separate test process: simulate app exit before the asynchronous close task fires. */
    public static class AppExit {
        public static void main(String[] args) throws Exception {
            if (args[0].equals("hold")) {
                Thread.sleep(15_000); // also bound the child's lifetime if cleanup regresses
                return;
            }
            Path root = ChildProcesses.ownWorkspace(Files.createDirectory(Path.of("own-run").toAbsolutePath()));
            Files.writeString(root.resolve("program.txt"), "sample");
            Process child = ChildProcesses.start(List.of(javaLauncher().toString(), "-cp",
                    System.getProperty("java.class.path"), AppExit.class.getName(), "hold"),
                    root, javaLauncher().getParent(), () -> false);
            Files.writeString(Path.of("child-pid.txt"), Long.toString(child.pid()));
            // Return from main deliberately without explicitly closing the process or folder.
        }
    }

    @Test void appExitTerminatesOnlyTheStartedChildAndCleansTheWorkingDirectory(@TempDir Path scratch) throws Exception {
        String classpath = Path.of(AppExit.class.getProtectionDomain().getCodeSource().getLocation().toURI())
                + File.pathSeparator + Path.of(ChildProcesses.class.getProtectionDomain().getCodeSource().getLocation().toURI());
        var launcher = javaLauncher();
        var app = ChildProcesses.start(List.of(launcher.toString(), "-cp", classpath, AppExit.class.getName(),"parent"),
                scratch, launcher.getParent(), () -> false);
        try {
            assertTrue(app.waitFor(10, TimeUnit.SECONDS));
            assertEquals(0, app.exitValue(), new String(app.getErrorStream().readAllBytes()));
            long pid = Long.parseLong(Files.readString(scratch.resolve("child-pid.txt")));
            assertFalse(ProcessHandle.of(pid).map(ProcessHandle::isAlive).orElse(false));
            assertFalse(Files.exists(scratch.resolve("own-run")));
        } finally {
            if (app.isAlive()) ChildProcesses.terminate(app);
        }
    }

    public static class SingleCarrier {
        public static void main(String[] args) throws Exception {
            // Write more than the size of a typical pipe. A child can wait for stdin
            // while the parent is simultaneously waiting for stdout and stderr.
            String input="中文\n".repeat(20_000);
            String source="""
                    public class Main {
                        public static void main(String[] args) throws Exception {
                            System.err.print("ready");
                            System.out.print(System.in.readAllBytes().length);
                        }
                    }
                    """;
            try (var judge=new Judge()) {
                var result=judge.run(source,input);
                if (!result.ok() || !result.stdout().equals("140000")) throw new AssertionError(result);
            }
        }
    }

    @Test void stdinCannotBeStarvedByOutputReaders(@TempDir Path scratch) throws Exception {
        String classpath=Path.of(SingleCarrier.class.getProtectionDomain().getCodeSource().getLocation().toURI())
                + File.pathSeparator + Path.of(ChildProcesses.class.getProtectionDomain().getCodeSource().getLocation().toURI())
                + File.pathSeparator + Path.of(cn.algostudio.core.Language.class.getProtectionDomain().getCodeSource().getLocation().toURI());
        Path launcher=javaLauncher();
        var app=ChildProcesses.start(List.of(launcher.toString(),"-Djdk.virtualThreadScheduler.parallelism=1",
                "-cp",classpath,SingleCarrier.class.getName()),scratch,launcher.getParent(),()->false);
        try {
            assertTrue(app.waitFor(30,TimeUnit.SECONDS),"Judge blocked while sending stdin");
            assertEquals(0,app.exitValue(),new String(app.getErrorStream().readAllBytes()));
        } finally {
            if (app.isAlive()) ChildProcesses.terminate(app);
        }
    }

    @Test void cleanupOnlyTargetsOwnTemporaryFolder(@TempDir Path scratch) throws Exception {
        Path own = ChildProcesses.ownWorkspace(Files.createTempDirectory(scratch, "test-lab-"));
        Files.writeString(Files.createDirectories(own.resolve("classes/course")).resolve("Main.class"), "example");
        Path unrelated = Files.writeString(scratch.resolve("notes.txt"), "keep me");
        ChildProcesses.erase(scratch);
        assertTrue(Files.isRegularFile(unrelated));
        assertTrue(Files.isDirectory(own));
        ChildProcesses.erase(own);
        assertFalse(Files.exists(own));
        Files.createDirectory(own);
        ChildProcesses.erase(own);
        assertTrue(Files.isDirectory(own), "the old workspace no longer belongs to the program");
        assertEquals("keep me", Files.readString(unrelated));
    }
}
