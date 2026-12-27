package cn.algostudio.debugger;

import com.sun.source.tree.ClassTree;
import com.sun.source.tree.CompilationUnitTree;
import com.sun.source.tree.ExpressionTree;
import com.sun.source.tree.IdentifierTree;
import com.sun.source.tree.MemberSelectTree;
import com.sun.source.tree.MethodTree;
import com.sun.source.util.JavacTask;

import javax.lang.model.element.Modifier;
import javax.tools.*;
import java.io.IOException;
import java.net.URI;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.ArrayDeque;
import java.util.List;
import java.util.Locale;
import java.util.Set;

/**
 * A short-lived compiler process. Parse the syntax tree to discover the source filename and
 * entry point; never load or initialise the student's classes in the JavaFX process.
 */
public final class CompilerWorker {
    private CompilerWorker() {}

    private static final class Source extends SimpleJavaFileObject {
        private final String contents;

        Source(String file, String contents) {
            super(URI.create("string:///" + file + ".java"), JavaFileObject.Kind.SOURCE);
            this.contents = contents;
        }

        @Override public CharSequence getCharContent(boolean ignoreEncodingErrors) { return contents; }
    }

    public static void main(String[] args) throws IOException {
        Locale.setDefault(Locale.SIMPLIFIED_CHINESE);
        JavaCompiler compiler = ToolProvider.getSystemJavaCompiler();
        if (compiler == null) {
            report(0, 0, "缺少系统 Java 编译器，请使用完整的 AlgoStudio 运行环境。");
            return;
        }
        String code = Files.readString(Path.of("source.txt"), StandardCharsets.UTF_8);
        if (code.startsWith("\uFEFF")) code = code.substring(1);
        var notes = new DiagnosticCollector<JavaFileObject>();
        List<String> options = List.of("-encoding", "UTF-8", "-proc:none", "-g:lines,source,vars",
                "-parameters", "-Xmaxerrs", "12", "-classpath", "classes", "-d", "classes");
        try (StandardJavaFileManager files = compiler.getStandardFileManager(notes, Locale.SIMPLIFIED_CHINESE, StandardCharsets.UTF_8)) {
            JavacTask parser = (JavacTask) compiler.getTask(null, files, notes, options, null,
                    List.of(new Source("Main", code)));
            CompilationUnitTree unit = parser.parse().iterator().next();
            if (reportErrors(notes)) return;
            String file = null;
            String pkg = packagePrefix(unit.getPackageName());
            var entry = new ArrayList<String>();
            for (var node : unit.getTypeDecls()) {
                if (!(node instanceof ClassTree type)) continue;
                String name = type.getSimpleName().toString();
                if (file == null || type.getModifiers().getFlags().contains(Modifier.PUBLIC)) file = name;
                discoverMain(type, name, entry);
            }
            if (file == null) {
                report(1, 1, "请定义带有 public static void main(String[] args) 的类。");
                return;
            }
            boolean success = compiler.getTask(null, files, notes, options, null, List.of(new Source(file, code))).call();
            if (reportErrors(notes)) return;
            if (!success || entry.isEmpty()) {
                report(0, 0, "没有可执行入口。请添加 public static void main(String[] args) 并在其中调用算法。");
                return;
            }
            String main = entry.contains("Main") ? "Main" : entry.contains(file) ? file : entry.getFirst();
            System.out.println("READY " + pkg + main);
        }
    }

    // The pretty-printed syntax tree can contain escaped characters. The class
    // loader and JDI both expect the original identifier names instead.
    private static String packagePrefix(ExpressionTree name) {
        if (name == null) return "";
        var parts = new ArrayDeque<String>();
        while (name instanceof MemberSelectTree select) {
            parts.addFirst(select.getIdentifier().toString());
            name = select.getExpression();
        }
        parts.addFirst(((IdentifierTree) name).getName().toString());
        return String.join(".", parts) + ".";
    }

    private static void discoverMain(ClassTree type, String name, List<String> entries) {
        for (var member : type.getMembers()) {
            if (member instanceof ClassTree nested) {
                discoverMain(nested, name + "$" + nested.getSimpleName(), entries);
            } else if (member instanceof MethodTree method && method.getName().contentEquals("main")
                    && method.getModifiers().getFlags().containsAll(Set.of(Modifier.PUBLIC, Modifier.STATIC))
                    && method.getReturnType().toString().equals("void") && method.getParameters().size() == 1) {
                String parameter = method.getParameters().getFirst().getType().toString();
                if (parameter.equals("String[]") || parameter.equals("java.lang.String[]")) entries.add(name);
            }
        }
    }

    private static boolean reportErrors(DiagnosticCollector<JavaFileObject> notes) {
        var errors = notes.getDiagnostics().stream().filter(d -> d.getKind() == Diagnostic.Kind.ERROR).toList();
        if (errors.isEmpty()) return false;
        var first = errors.getFirst();
        StringBuilder message = new StringBuilder();
        for (var d : errors) {
            if (d.getLineNumber() > 0) message.append("第 ").append(d.getLineNumber()).append(" 行，第 ")
                    .append(d.getColumnNumber()).append(" 列   ");
            message.append(d.getMessage(Locale.SIMPLIFIED_CHINESE)).append('\n');
        }
        report(first.getLineNumber(), first.getColumnNumber(), message.toString().stripTrailing());
        return true;
    }

    private static void report(long line, long column, String message) {
        System.out.println("ERROR " + Math.max(0, line) + " " + Math.max(0, column));
        System.out.println(message);
    }
}
