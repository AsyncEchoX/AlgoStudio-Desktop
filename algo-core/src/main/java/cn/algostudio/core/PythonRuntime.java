package cn.algostudio.core;

import java.nio.file.*;

/** CPython is already bundled alongside GDB, including its matching standard library. */
public final class PythonRuntime {
    private PythonRuntime() {}
    public static Path executable() {
        String home = System.getProperty("algostudio.cpp.home");
        if (home == null || home.isBlank()) home = System.getenv("ALGOSTUDIO_CPP_HOME");
        Path dir = home == null || home.isBlank()
                ? Path.of(System.getProperty("java.home")).getParent().resolve("cpp")
                : Path.of(home).toAbsolutePath().normalize();
        return dir.resolve("bin").resolve("python.exe");
    }
    public static boolean available() {
        try { return Files.isRegularFile(executable()); }
        catch (InvalidPathException | SecurityException e) { return false; }
    }
}
