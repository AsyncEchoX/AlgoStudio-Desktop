package cn.algostudio.library;

import cn.algostudio.core.*;
import java.io.*;
import java.lang.reflect.InvocationTargetException;
import java.net.URL;
import java.net.URLClassLoader;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;
import javax.tools.*;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import static org.junit.jupiter.api.Assertions.*;

/** Exercise the short methods independently of the fully explained solution and its animation code. */
class RecTemplateTest {
    @Test void sourceLineBreaksAndNewlineLiteralsDoNotConflict() {
        assertEquals("int i=0;\nchar c='\\n';\nString end=\"\\n\";",
                Catalog.decodeTemplate("int i=0;\\nchar c='\\\\n';\\nString end=\"\\\\n\";"));
        assertEquals("x\\ty",Catalog.decodeTemplate("x\\ty"));
        var source=Catalog.get("comments-flat").template();
        assertTrue(source.contains("String.join(\"\\n\", source)"));
        assertTrue(source.contains("!= '\\n'"));
        assertFalse(source.contains("\"\n\""));
    }

    @Test void compileAndRunShortMethods(@TempDir Path temp) throws Exception {
        verify(Catalog.all(), temp);
    }

    // Accepts methods/fields intended for the body of Solution, with java.util and java.io available.
    static void verify(Collection<Lesson> lessons, Path temp) throws Exception {
        JavaCompiler javac = ToolProvider.getSystemJavaCompiler();
        assertNotNull(javac);
        List<File> sources = new ArrayList<>();
        for (Lesson lesson : lessons) {
            String pkg = namespace(lesson);
            String entry = lesson.acm().substring(lesson.solution().length());
            String source = "package " + pkg + ";\n" + """
                import java.util.*;
                import java.io.*;
                class Solution {
                %s
                }
                public class TemplateProbe {
                    public static Object sample(String input) throws Exception {
                        In in = new In(new BufferedReader(new StringReader(input + "\\n")));
                        return Main.solve(in, new Solution());
                    }
                }
                """.formatted(lesson.template()) + entry.replace("public class Main {", "class Main {");
            Path path = Files.createDirectories(temp.resolve(pkg)).resolve("TemplateProbe.java");
            Files.writeString(path, source, StandardCharsets.UTF_8);
            sources.add(path.toFile());
        }
        DiagnosticCollector<JavaFileObject> diagnostics = new DiagnosticCollector<>();
        try (var manager = javac.getStandardFileManager(diagnostics, Locale.ROOT, StandardCharsets.UTF_8)) {
            var units = manager.getJavaFileObjectsFromFiles(sources);
            var flags = List.of("-proc:none", "--release", "21", "-d", temp.toString());
            boolean built = javac.getTask(null, manager, diagnostics, flags, null, units).call();
            assertTrue(built, () -> diagnostics.getDiagnostics().toString());
        }
        try (var loader = new URLClassLoader(new URL[]{temp.toUri().toURL()}, ClassLoader.getPlatformClassLoader())) {
            for (Lesson lesson : lessons) {
                var probe = loader.loadClass(namespace(lesson) + ".TemplateProbe").getMethod("sample", String.class);
                for (Example e : lesson.examples()) {
                    String context = lesson.id() + " " + e.input().replace('\n', '|');
                    Object value;
                    try {
                        value = probe.invoke(null, e.input());
                    } catch (InvocationTargetException problem) {
                        throw new AssertionError(context, problem.getCause());
                    }
                    String output = Arrays.deepToString(new Object[]{value});
                    assertEquals(e.expected(), output.substring(1, output.length() - 1), context);
                }
            }
        }
    }

    private static String namespace(Lesson lesson) {
        return "template_" + lesson.id().replace('-', '_');
    }
}
