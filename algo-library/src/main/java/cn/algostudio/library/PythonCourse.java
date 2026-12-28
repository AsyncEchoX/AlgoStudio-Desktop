package cn.algostudio.library;

import cn.algostudio.core.PythonRuntime;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.util.*;
import java.util.concurrent.*;

/** Only bundled teaching code runs here. Editable user code goes through the laboratory. */
public final class PythonCourse {
    private PythonCourse() {}
    // Keep the source and user input off the command line and out of the file system.
    // A byte count frames UTF-8 source, then the script owns the remaining stdin stream.
    private static final String BOOT = """
            import sys
            data = sys.stdin.buffer
            size = int(data.readline())
            code = data.read(size)
            exec(compile(code, 'main.py', 'exec'), {'__name__': '__main__'})
            """;
    static String run(String source, String input) throws Exception {
        var python = PythonRuntime.executable();
        if (!Files.isRegularFile(python))
            throw new FileNotFoundException("找不到内置 Python，请重新安装或完整解压便携版。");
        ProcessBuilder builder = new ProcessBuilder(python.toString(), "-I", "-B", "-S", "-X", "utf8", "-c", BOOT)
                .directory(python.getParent().toFile()).redirectErrorStream(true);
        var env = builder.environment();
        env.keySet().removeIf(k -> !Set.of("SYSTEMROOT","WINDIR","TEMP","TMP","SYSTEMDRIVE")
                .contains(k.toUpperCase(Locale.ROOT)));
        String win = System.getenv().getOrDefault("SystemRoot", "C:\\Windows");
        env.put("PATH", python.getParent() + ";" + win + "\\System32;" + win);
        byte[] code = source.getBytes(StandardCharsets.UTF_8);
        var child = builder.start();
        try (var pool = Executors.newVirtualThreadPerTaskExecutor()) {
            try {
                Future<?> writer = pool.submit(() -> {
                    try (OutputStream out = child.getOutputStream()) {
                        out.write((code.length + "\n").getBytes(StandardCharsets.US_ASCII));
                        out.write(code);
                        out.write((input + "\n").getBytes(StandardCharsets.UTF_8));
                    }
                    return null;
                });
                Future<String> reader = pool.submit(() -> {
                    try (InputStream in = child.getInputStream()) {
                        byte[] bytes = in.readNBytes(8_388_609);
                        if (bytes.length > 8_388_608) {
                            child.destroyForcibly();
                            throw new IOException("Python 输出过长，请缩小输入。");
                        }
                        return new String(bytes, StandardCharsets.UTF_8).replace("\r\n","\n").replaceFirst("\\n\\z","");
                    }
                });
                if (!child.waitFor(8,TimeUnit.SECONDS)) throw new IOException("Python 课程运行超时，请缩小输入。");
                String text = reader.get(3,TimeUnit.SECONDS);
                if (child.exitValue() != 0) throw new IllegalArgumentException("Python 运行失败（" + child.exitValue() + "）" + text);
                writer.get(3,TimeUnit.SECONDS);
                return text;
            } finally {
                if (child.isAlive()) child.destroyForcibly();
            }
        }
    }
}
