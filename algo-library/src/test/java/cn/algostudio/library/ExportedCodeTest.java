package cn.algostudio.library;

import cn.algostudio.core.*;
import org.junit.jupiter.api.*;
import org.junit.jupiter.api.io.TempDir;
import javax.tools.*;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.net.*;
import java.lang.reflect.*;
import java.util.*;
import static org.junit.jupiter.api.Assertions.*;

/** Compile every visible solution (without probes) and run every fixture against its actual ACM entry point. */
class ExportedCodeTest {
    @TempDir Path temp;
    @Test void compileAndRunAllExports() throws Exception {
        JavaCompiler javac=ToolProvider.getSystemJavaCompiler();
        assertNotNull(javac);
        var files=new ArrayList<File>();
        for(Lesson lesson:Catalog.all()){
            String pkg="case_"+lesson.id().replace('-','_');
            Path dir=Files.createDirectories(temp.resolve(pkg));
            Path file=dir.resolve("Main.java");
            Files.writeString(file,"package "+pkg+";\n"+lesson.acm());
            files.add(file.toFile());
        }
        var diagnostics=new DiagnosticCollector<JavaFileObject>();
        try(var fm=javac.getStandardFileManager(diagnostics,Locale.ROOT, StandardCharsets.UTF_8)){
            boolean success=javac.getTask(null,fm,diagnostics,List.of("-proc:none","--release","21","-d",temp.toString()),
                null,fm.getJavaFileObjectsFromFiles(files)).call();
            assertTrue(success,()->diagnostics.getDiagnostics().toString());
        }
        InputStream in=System.in;PrintStream out=System.out;
        try(var loader=new URLClassLoader(new URL[]{temp.toUri().toURL()},ClassLoader.getPlatformClassLoader())){
            for(Lesson l:Catalog.all()){
                var main=loader.loadClass("case_"+l.id().replace('-','_')+".Main").getMethod("main",String[].class);
                for(Example e:l.examples()){
                    ByteArrayOutputStream sink=new ByteArrayOutputStream();
                    System.setOut(new PrintStream(sink,true,StandardCharsets.UTF_8));
                    System.setIn(new ByteArrayInputStream((e.input()+"\n").getBytes(StandardCharsets.UTF_8)));
                    try{main.invoke(null,(Object)new String[0]);}
                    catch(InvocationTargetException err){throw new AssertionError(l.id()+" "+e.input(),err.getCause());}
                    assertEquals(e.expected(),sink.toString(StandardCharsets.UTF_8).stripTrailing(),l.id()+" "+e.input());
                }
            }
        }finally{System.setIn(in);System.setOut(out);}
    }
}