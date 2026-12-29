package cn.algostudio.debugger;

import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.BasicFileAttributes;
import java.nio.file.attribute.FileTime;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.TimeUnit;
import java.util.function.BooleanSupplier;

/** Shared lifetime and environment policy for processes created by this application only. */
final class ChildProcesses {
    private static final Object GATE = new Object();
    private static final Set<Process> OWNED = ConcurrentHashMap.newKeySet();
    private record Workspace(Object key, FileTime created) {}
    private static final Map<Path,Workspace> FOLDERS = new ConcurrentHashMap<>();
    private static boolean shuttingDown;

    static {
        Runtime.getRuntime().addShutdownHook(Thread.ofPlatform().name("algostudio-child-cleanup").unstarted(() -> {
            List<Process> active;
            synchronized (GATE) {
                shuttingDown = true;
                active = List.copyOf(OWNED);
                for (Process p : active) if (p.isAlive()) {
                    try { terminate(p); } catch (RuntimeException ignored) { }
                }
            }
            for (Process p : active) {
                try { p.waitFor(750, TimeUnit.MILLISECONDS); }
                catch (InterruptedException stop) { Thread.currentThread().interrupt(); break; }
            }
            // A final application close can precede the asynchronous Judge/Lab cleanup.
            for (Path folder : List.copyOf(FOLDERS.keySet())) erase(folder);
            CppToolchain.releaseToolAliases();
        }));
    }

    private ChildProcesses() {}

    // On JDK 21 a blocking native pipe can pin a virtual thread to its carrier.
    // Keep stdout/stderr readers, the stdin writer and deadlines independent even
    // when the scheduler has only one worker and a child waits for EOF on stdin.
    static Thread worker(String role, Runnable task) {
        return Thread.ofPlatform().daemon().name("algostudio-child-"+role)
                .inheritInheritableThreadLocals(false).start(task);
    }

    /** Register only freshly created per-run directories, never the shared temp directory. */
    static Path ownWorkspace(Path fresh) throws IOException {
        var attrs = Files.readAttributes(fresh, BasicFileAttributes.class, LinkOption.NOFOLLOW_LINKS);
        var key = new Workspace(attrs.fileKey(), attrs.creationTime());
        synchronized (GATE) {
            if (shuttingDown) {
                Files.deleteIfExists(fresh);
                throw new InterruptedIOException("已停止运行。");
            }
            FOLDERS.put(fresh, key);
        }
        return fresh;
    }

    static Process start(List<String> command, Path folder, Path bin, BooleanSupplier cancelled) throws IOException {
        var builder = new ProcessBuilder(command).directory(folder.toFile());
        Map<String,String> env = builder.environment();
        // Never inherit the desktop session, user-specific launch options or compiler search paths.
        env.clear();
        String local = folder.toAbsolutePath().toString();
        String path = bin.toAbsolutePath().toString();
        if (File.separatorChar == '\\') {
            String windows = Objects.requireNonNullElse(System.getenv("SystemRoot"), "C:\\Windows");
            env.put("SystemRoot", windows);
            env.put("WINDIR", windows);
            path += ";" + Path.of(windows, "System32") + ";" + windows;
        } else path += ":/usr/bin:/bin";
        env.put("PATH", path);
        env.put("TMP", local);
        env.put("TEMP", local);
        env.put("TMPDIR", local);
        env.put("HOME", local);
        env.put("LANG", "C.UTF-8");
        env.put("LC_ALL", "C.UTF-8");
        if (command.getFirst().endsWith("gdb.exe")) {
            env.put("PYTHONNOUSERSITE", "1");
            env.put("PYTHONDONTWRITEBYTECODE", "1");
        }
        synchronized (GATE) {
            if (shuttingDown || cancelled.getAsBoolean()) throw new InterruptedIOException("已停止运行。");
            Process process = builder.start();
            OWNED.add(process);
            process.onExit().thenAccept(OWNED::remove);
            return process;
        }
    }

    static void terminate(Process process) {
        try {
            process.descendants().forEach(child -> {
                try { child.destroyForcibly(); } catch (RuntimeException ignored) { }
            });
        } finally {
            process.destroyForcibly();
        }
    }

    static void erase(Path root) {
        if (root == null) return;
        Workspace owned = FOLDERS.get(root);
        if (owned == null) return;
        synchronized (owned) {
            if (FOLDERS.get(root) != owned) return;
            for (int attempt = 0; attempt < 3; attempt++) {
                try {
                    if (Files.exists(root, LinkOption.NOFOLLOW_LINKS)) eraseContents(root, owned);
                    FOLDERS.remove(root, owned);
                    return;
                } catch (IOException | SecurityException locked) {
                    // Windows can retain an executable lock for several milliseconds after exit.
                    if (attempt == 2) return;
                    try { Thread.sleep(30L * (attempt + 1)); }
                    catch (InterruptedException stopped) { Thread.currentThread().interrupt(); return; }
                }
            }
        }
    }

    private static void eraseContents(Path root, Workspace owned) throws IOException {
        var current = Files.readAttributes(root, BasicFileAttributes.class, LinkOption.NOFOLLOW_LINKS);
        // Resolving the full path would require listing the system Temp parent, which
        // Windows intentionally denies to ordinary users even for their own subfolders.
        if (!current.isDirectory() || current.isSymbolicLink() || current.isOther()
                || !Objects.equals(owned.key(), current.fileKey())
                || owned.key() == null && !owned.created().equals(current.creationTime())) return;
        Files.walkFileTree(root, new SimpleFileVisitor<>() {
            @Override public FileVisitResult preVisitDirectory(Path dir, BasicFileAttributes attrs) throws IOException {
                // Windows junctions can present as directories even without FOLLOW_LINKS.
                if (attrs.isOther() || attrs.isSymbolicLink()) return FileVisitResult.SKIP_SUBTREE;
                return FileVisitResult.CONTINUE;
            }
            @Override public FileVisitResult visitFile(Path file, BasicFileAttributes attrs) throws IOException {
                Files.deleteIfExists(file);
                return FileVisitResult.CONTINUE;
            }
            @Override public FileVisitResult postVisitDirectory(Path folder, IOException error) throws IOException {
                if (error != null) throw error;
                Files.deleteIfExists(folder);
                return FileVisitResult.CONTINUE;
            }
        });
    }
}
