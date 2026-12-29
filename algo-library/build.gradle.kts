plugins { `java-library` }

// The installer also reads this receipt in its isolated sparse checkout.
tasks.processResources { from(rootProject.file("tools/installer/catalog.properties")) }
tasks.processTestResources {
    from(rootProject.file("docs/codetop-20261229.tsv"))
    from(rootProject.file("docs/codetop-link-aliases.tsv"))
    from(rootProject.file("docs/codetop-database.tsv"))
}

val generated = layout.buildDirectory.dir("generated/sources/lessons")
val resources = layout.projectDirectory.dir("src/main/resources")
val weaveLessons = tasks.register("weaveLessons") {
    inputs.dir(resources.dir("lessons"))
    inputs.file(resources.file("In.java.txt"))
    outputs.dir(generated)
    doLast {
        val folder = generated.get().asFile.resolve("cn/algostudio/library")
        folder.mkdirs()
        val written = mutableSetOf<String>()
        fun emit(name:String, src:String) {
            val file = folder.resolve("$name.java")
            written.add(file.name)
            val contents = "package cn.algostudio.library;\n\n$src\n"
            if (!file.isFile || file.readText()!=contents) file.writeText(contents)
        }
        val imports = """
            import java.util.*;
            import java.io.*;
            import cn.algostudio.core.*;
            import cn.algostudio.engine.TraceBuilder;
            import cn.algostudio.core.Board.*;
            import static cn.algostudio.core.Board.Shape.*;
            import static cn.algostudio.core.Board.Kind.*;
            import static cn.algostudio.core.Board.Mark.*;
            import static cn.algostudio.core.Op.*;
        """.trimIndent()
        emit("In","import java.io.*;\nimport java.util.*;\n"+resources.file("In.java.txt").asFile.readText())
        val table=StringBuilder("import cn.algostudio.core.*;\nimport java.util.*;\n\nfinal class Index {\n    static void load(Map<String,Algorithm> index) {\n")

        for (file in resources.dir("lessons").asFile.listFiles()!!.filter { it.extension=="algo" }.sortedBy { it.name }) {
            val id=file.nameWithoutExtension
            require(id.matches(Regex("[a-z0-9-]+"))) { "非法课程名 $id" }
            val cls="L_"+id.replace("-","_")
            val lines=file.readLines()
            val sep=lines.indexOf("%%")
            require(sep>0) { "$id 缺少 %% 标记" }
            val adapter=lines.take(sep).first { it.startsWith("run=") }.substring(4)
            var line=4
            var resultLine=5
            val body=StringBuilder()
            val locations=mutableListOf<Int>()
            val visible=mutableMapOf<String,Int>()
            for (s in lines.drop(sep+1)) {
                val trimmed=s.trimStart()
                val hidden=trimmed.startsWith("//>") || trimmed.startsWith("//<")
                if (hidden) {
                    var probe=trimmed.substring(3).trimStart()
                    val n=if(probe.startsWith("@")) {
                        val anchor=probe.substring(1).substringBefore("@").trim()
                        probe=probe.substring(1).substringAfter("@").trimStart()
                        requireNotNull(visible[anchor]) { "$id 未找到行标记 $anchor" }
                    } else if(trimmed[2]=='>') line else line+1
                    locations.add(n)
                    body.append("        ").appendLine(probe.replace(".step(", ".line($n).step(").replace(".enter(", ".line($n).enter("))
                } else {
                    line++
                    locations.add(line)
                    visible[s.substringBefore("//").trim()]=line
                    if(s.substringBefore("//").contains(Regex("""\breturn\b"""))) resultLine=line
                    body.appendLine(s)
                }
            }
            val prefix="""
$imports

final class $cls {
    private static final int[] LINES={${locations.joinToString(",")}};
    static class Solution {
        private final TraceBuilder t=new TraceBuilder().sourceMap(Solution.class,START_LINE,LINES);
""".trimIndent()
            // emit prepends a package line and a blank line. The body starts immediately after prefix.
            val start=prefix.lines().size+3
            emit(cls, """
${prefix.replace("START_LINE",start.toString())}
$body
    }
    static Object solve(In in, Solution s) throws Exception { $adapter }
    static Trace run(String input) throws Exception {
        if (input.length()>65_536) throw new IllegalArgumentException("课程输入最多 65,536 个字符，请缩小示例。");
        In in=new In(new BufferedReader(new StringReader(input)));
        Solution s=new Solution();
        try {
            Object value=solve(in,s);
            in.end();
            return s.t.finish(value,$resultLine);
        } catch (ArithmeticException ex) {
            throw new IllegalArgumentException("数值溢出或除数为零，请调整输入。",ex);
        } catch (StackOverflowError err) {
            throw new IllegalArgumentException("调用层数过多，请缩小输入。",err);
        }
    }
}
""".trimIndent())
            table.appendLine("        index.put(\"$id\", $cls::run);")
        }
        emit("Index",table.append("    }\n}").toString())
        folder.listFiles()?.filter { it.extension=="java" && it.name !in written }?.forEach { it.delete() }
    }
}
sourceSets.main { java.srcDir(weaveLessons) }

val cppHome = providers.environmentVariable("ALGOSTUDIO_CPP_HOME")
    .orElse(rootProject.layout.buildDirectory.dir("toolchain/cpp").map { it.asFile.absolutePath })
val nativeSource = layout.buildDirectory.file("cpp/lessons.cpp")
val nativeExecutable = layout.buildDirectory.file("cpp/algostudio-lessons.exe")
val emitCpp = tasks.register<JavaExec>("emitCpp") {
    dependsOn(tasks.classes)
    classpath=sourceSets.main.get().runtimeClasspath
    mainClass.set("cn.algostudio.library.CppBuild")
    outputs.file(nativeSource)
    args(nativeSource.get().asFile.absolutePath)
}
val compileNative = tasks.register<Exec>("compileNative") {
    dependsOn(emitCpp)
    val home=file(cppHome.get())
    val compiler=home.resolve("bin/g++.exe")
    inputs.file(nativeSource)
    inputs.property("toolchain",home.absolutePath)
    inputs.file(compiler)
    outputs.file(nativeExecutable)
    workingDir(layout.buildDirectory.dir("cpp"))
    environment("PATH",home.resolve("bin").absolutePath+";"+System.getenv("PATH"))
    commandLine(compiler.absolutePath,"-std=c++20","-no-canonical-prefixes","-idirafter",home.resolve("include").absolutePath,
        "-L"+home.resolve("lib").absolutePath,"-finput-charset=UTF-8","-fexec-charset=UTF-8",
        "-O1","-static","-s","-fmax-errors=10","lessons.cpp","-o",nativeExecutable.get().asFile.name)
}

tasks.register<JavaExec>("courseRelease") {
    group="distribution"
    description="Generate exercise ZIP and coverage after running the full native parity suite."
    dependsOn(tasks.testClasses)
    mustRunAfter(tasks.test)
    classpath=sourceSets.test.get().runtimeClasspath
    mainClass.set("cn.algostudio.library.CourseRelease")
    maxHeapSize="640m"
    jvmArgs("-Dfile.encoding=UTF-8","-Dstdout.encoding=UTF-8","-Dstderr.encoding=UTF-8")
    val results=layout.buildDirectory.file("reports/cpp-parity/results.tsv")
    val python=layout.buildDirectory.file("reports/python-parity/results.tsv")
    args(layout.buildDirectory.dir("release").get().asFile.absolutePath, results.get().asFile.absolutePath,
        python.get().asFile.absolutePath)
}
