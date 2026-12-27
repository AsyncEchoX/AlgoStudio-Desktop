package cn.algostudio.debugger;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import java.util.concurrent.TimeUnit;
import java.util.function.BooleanSupplier;

/** Resolve only the explicit offline toolchain. Never fall back to a different g++ from PATH. */
public final class CppToolchain {
    private CppToolchain() {}
    public static Path home() {
        String custom = System.getProperty("algostudio.cpp.home");
        if (custom == null || custom.isBlank()) custom = System.getenv("ALGOSTUDIO_CPP_HOME");
        return custom != null && !custom.isBlank() ? Path.of(custom).toAbsolutePath().normalize()
                : Path.of(System.getProperty("java.home")).getParent().resolve("cpp");
    }
    public static boolean available() {
        try {
            Path bin = home().resolve("bin");
            return Files.isRegularFile(bin.resolve("g++.exe")) && Files.isRegularFile(bin.resolve("gdb.exe"));
        } catch (InvalidPathException | SecurityException ex) { return false; }
    }

    // This helper runs only for non-ASCII paths, with the bundled Python in isolated mode. It
    // neither invokes a shell nor creates links. Verify that the OS alias points to the same file.
    private static final String SHORT_NAME = """
            import ctypes,sys
            out=ctypes.create_unicode_buffer(32768)
            size=ctypes.windll.kernel32.GetShortPathNameW(sys.argv[1],out,len(out))
            if 0<size<len(out) and out.value.isascii():
                sys.stdout.buffer.write(out.value.encode('ascii'))
            """;

    static Path nativePath(Path path, BooleanSupplier cancelled) throws InterruptedException {
        if (ascii(path)) return path;
        Path bin = home().resolve("bin");
        Path python = bin.resolve("python.exe");
        if (!Files.isRegularFile(python)) return path;
        Process process = null;
        try {
            process = ChildProcesses.start(List.of(python.toString(), "-I", "-B", "-S", "-c", SHORT_NAME,
                    path.toAbsolutePath().toString()), bin, bin, cancelled);
            long end = System.nanoTime() + TimeUnit.SECONDS.toNanos(5);
            while (!process.waitFor(50,TimeUnit.MILLISECONDS)) {
                if (cancelled.getAsBoolean() || System.nanoTime() >= end) return path;
            }
            if (process.exitValue() != 0) return path;
            var bytes = process.getInputStream().readNBytes(4096);
            if (bytes.length == 0) return path;
            Path alias = Path.of(new String(bytes, StandardCharsets.US_ASCII));
            return alias.isAbsolute() && ascii(alias) && Files.isSameFile(path, alias) ? alias : path;
        } catch (IOException | InvalidPathException ignored) {
            return path;
        } finally {
            if (process != null && process.isAlive()) ChildProcesses.terminate(process);
        }
    }

    // GNU ld can lose non-ASCII characters when GCC resolves its own installation.
    // Use a checked NTFS alias only if Windows cannot provide an ASCII short name.
    // The private alias folder is separate from every recursively cleaned code workspace.
    private static final Map<Path,Path> TOOL_ALIASES = new HashMap<>();
    private static final String LINK = """
            import _winapi, os, sys
            target, alias = sys.argv[1:]
            _winapi.CreateJunction(target, alias)
            if not os.path.samefile(target, alias): raise ValueError('unexpected compiler directory')
            """;

    static synchronized Path compilerHome(BooleanSupplier cancelled) throws IOException, InterruptedException {
        Path original = home();
        if (ascii(original)) return original;
        Path existing = TOOL_ALIASES.get(original);
        if (existing != null && Files.isSameFile(existing, original)) return existing;
        Path shortName = nativePath(original, cancelled);
        if (ascii(shortName)) return shortName;
        Path holder = workspace(cancelled);
        Path alias = holder.resolve("cpp");
        Path bin = original.resolve("bin");
        Process helper = null;
        try {
            helper = ChildProcesses.start(List.of(bin.resolve("python.exe").toString(), "-I", "-S", "-B", "-c",
                    LINK, original.toString(), alias.toString()), holder, bin, cancelled);
            long end = System.nanoTime() + TimeUnit.SECONDS.toNanos(8);
            while (!helper.waitFor(50, TimeUnit.MILLISECONDS)) {
                if (cancelled.getAsBoolean() || System.nanoTime() >= end)
                    throw new IOException("已取消工具链目录检查或操作超时。");
            }
            if (helper.exitValue() != 0 || !Files.isSameFile(alias, original)
                    || !Files.isSameFile(alias.resolve("bin/g++.exe"), bin.resolve("g++.exe")))
                throw new IOException("无法创建 C++ 工具链的临时路径。请将整个应用移到较短的英文目录后重试。");
            TOOL_ALIASES.put(original, alias);
            return alias;
        } finally {
            if (helper != null && helper.isAlive()) ChildProcesses.terminate(helper);
            if (!alias.equals(TOOL_ALIASES.get(original))) unlinkAlias(alias);
        }
    }

    // Single-entry deletes only. Do not walk, resolve or recursively delete a junction.
    private static void unlinkAlias(Path alias) {
        try { Files.deleteIfExists(alias); } catch (IOException | SecurityException ignored) { }
        try { Files.deleteIfExists(alias.getParent()); } catch (IOException | SecurityException ignored) { }
    }
    static synchronized void releaseToolAliases() {
        TOOL_ALIASES.values().forEach(CppToolchain::unlinkAlias);
        TOOL_ALIASES.clear();
    }

    static Path workspace(BooleanSupplier cancelled) throws IOException, InterruptedException {
        String alternate = System.getProperty("algostudio.cpp.temp");
        Path temp = Path.of(alternate == null || alternate.isBlank() ? System.getProperty("java.io.tmpdir") : alternate);
        temp = nativePath(temp, cancelled);
        if (ascii(temp)) return Files.createTempDirectory(temp, "algostudio-cpp-");
        // MinGW's native target can resolve a Unicode filename yet fail at CreateProcessA. On such
        // accounts use the system temporary directory with an explicit ACL permitting this user.
        Path machineTemp = Path.of(Objects.requireNonNullElse(System.getenv("SystemRoot"), "C:\\Windows"), "Temp");
        try {
            UserPrincipal account = machineTemp.getFileSystem().getUserPrincipalLookupService()
                    .lookupPrincipalByName(System.getProperty("user.name"));
            var acl = AclEntry.newBuilder().setType(AclEntryType.ALLOW).setPrincipal(account)
                    .setFlags(AclEntryFlag.FILE_INHERIT, AclEntryFlag.DIRECTORY_INHERIT)
                    .setPermissions(EnumSet.allOf(AclEntryPermission.class)).build();
            return Files.createTempDirectory(machineTemp, "algostudio-cpp-", new FileAttribute<List<AclEntry>>() {
                @Override public String name() { return "acl:acl"; }
                @Override public List<AclEntry> value() { return List.of(acl); }
            });
        } catch (IOException | RuntimeException error) {
            throw new IOException("GDB 需要可写的英文临时目录，请配置 algostudio.cpp.temp。", error);
        }
    }

    static boolean ascii(Path path) {
        return path.toAbsolutePath().toString().chars().allMatch(c -> c < 128);
    }
}
