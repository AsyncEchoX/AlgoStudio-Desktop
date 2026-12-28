package cn.algostudio.library;

import cn.algostudio.core.*;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.condition.EnabledIfSystemProperty;
import org.junit.jupiter.api.io.TempDir;

import java.nio.file.*;
import java.util.*;
import java.util.concurrent.TimeUnit;
import static cn.algostudio.library.CppParityTest.*;
import static java.nio.charset.StandardCharsets.UTF_8;
import static org.junit.jupiter.api.Assertions.*;

/** Use the very same random inputs, explicit boundaries and rejected cases as the C++ suite. */
@EnabledIfSystemProperty(named="algostudio.cpp.runner", matches=".+")
class PythonParityTest {
    private static final String BATCH = """
            from contextlib import redirect_stdout
            from pathlib import Path
            import io, sys

            programs = {}
            with open('input.tsv', encoding='utf8') as tests, open('output.tsv', 'w', encoding='utf8') as out:
                for row in tests:
                    name, raw = row.rstrip('\\n').split('\\t')
                    if name not in programs:
                        programs[name] = compile(Path(name).read_text(encoding='utf8'), name, 'exec')
                    sys.stdin = io.StringIO(bytes.fromhex(raw).decode('utf8') + '\\n')
                    try:
                        with redirect_stdout(io.StringIO()) as text:
                            exec(programs[name], {'__name__': '__main__'})
                        result = '+' + text.getvalue().removesuffix('\\n')
                    except (ValueError, ArithmeticError) as ex:
                        result = '-' + str(ex)
                    except Exception as ex:
                        result = '!' + repr(ex)
                    out.write(result.encode('utf8').hex() + '\\n')
            """;

    @Test void matchAllProgramsAndHandouts(@TempDir(factory=Scratch.class) Path dir) throws Exception {
        assertTrue(PythonRuntime.available());
        var fixtures=readFixtures();
        var courses=Catalog.all().stream().sorted(Comparator.comparing(Lesson::id)).toList();
        List<Check> checks=new ArrayList<>();
        var hex=HexFormat.of();
        try (var input=Files.newBufferedWriter(dir.resolve("input.tsv"),UTF_8)) {
            for (int i=0; i<courses.size(); i++) {
                Lesson course=courses.get(i);
                Lesson py=PythonCatalog.get(course.id());
                assertTrue(py.acm().startsWith(py.solution()));
                String adapter=py.acm().substring(py.solution().length());
                Files.writeString(dir.resolve(2*i+".py"),py.acm(),UTF_8);
                Files.writeString(dir.resolve((2*i+1)+".py"),py.template()+adapter,UTF_8);
                appendChecks(checks,2*i,course,fixtures.get(course.id()));
            }
            for (Check c:checks) input.write(c.entry()+".py\t"+hex.formatHex(c.input().getBytes(UTF_8))+"\n");
        }
        Process child=new ProcessBuilder(PythonRuntime.executable().toString(),"-I","-B","-S","-X","utf8","-c",BATCH)
                .directory(dir.toFile()).redirectErrorStream(true).redirectOutput(dir.resolve("run.log").toFile()).start();
        try {
            assertTrue(child.waitFor(180,TimeUnit.SECONDS),"Python 对照测试超时");
            assertEquals(0,child.exitValue(),Files.readString(dir.resolve("run.log"),UTF_8));
        } finally { if (child.isAlive()) child.destroyForcibly(); }
        int[] totals=new int[Kind.values().length];
        int[][] counts=new int[courses.size()][totals.length];
        var errors=new LinkedHashMap<String,String>();
        try (var answers=Files.newBufferedReader(dir.resolve("output.tsv"),UTF_8)) {
            for (Check c:checks) {
                String row=answers.readLine();
                assertNotNull(row,c::location);
                String answer=new String(hex.parseHex(row),UTF_8);
                boolean ok=c.kind()==Kind.REJECT ? answer.startsWith("-") : answer.equals("+"+c.expected());
                if (!ok) errors.putIfAbsent(c.id()+" "+c.kind(),
                        c.location()+" 预期 "+c.expected()+" 实际 "+answer);
                counts[c.entry()/2][c.kind().ordinal()]++;
                totals[c.kind().ordinal()]++;
            }
            assertNull(answers.readLine());
        }
        Path dest=Files.createDirectories(buildDirectory().resolve("reports/python-parity"));
        Files.write(dest.resolve("mismatches.txt"), errors.values(),UTF_8);
        assertTrue(errors.isEmpty(), () -> String.join("\n",errors.values()));
        int examples=courses.stream().mapToInt(x->x.examples().size()).sum();
        assertEquals(examples,totals[Kind.SAMPLE.ordinal()]);
        assertEquals(examples,totals[Kind.TEMPLATE.ordinal()]);
        assertEquals(RANDOM_CASES*courses.size(),totals[Kind.RANDOM.ordinal()]);
        try (var report=Files.newBufferedWriter(dest.resolve("results.tsv"),UTF_8)) {
            report.write("lesson\tseed\trandom\tsample\tboundary\tunicode\tempty\treject\ttemplate\tstatus\n");
            for (int i=0; i<courses.size(); i++) {
                String id=courses.get(i).id();
                report.write(id+"\t"+seed(id)+columns(counts[i])+"\tPASS\n");
            }
            report.write("TOTAL\t"+SEED+columns(totals)+"\tPASS\n");
        }
    }
}
