import cn.algostudio.library.Catalog;
import cn.algostudio.library.CppCatalog;
import cn.algostudio.library.PythonCatalog;
import java.nio.file.Path;
import java.io.PrintWriter;
import java.nio.charset.StandardCharsets;
import java.util.*;

/** Record the exact teaching lines served by the installed course library. */
public final class FrameIndex {
    public static void main(String[] args) throws Exception {
        int cases=0, steps=0;
        var order=new LinkedHashSet<>(Catalog.STARS);
        order.add("list-editor");
        Catalog.all().forEach(course -> order.add(course.id()));
        if (args.length > 1) {
            var wanted = new LinkedHashSet<>(Arrays.asList(args[1].split(",")));
            if (!order.containsAll(wanted)) throw new IllegalArgumentException("Unknown course");
            order.retainAll(wanted);
        }
        try (var out=new PrintWriter(Path.of(args[0]).toFile(),StandardCharsets.UTF_8)) {
            for (String id:order) {
                var j=Catalog.get(id);
                var c=CppCatalog.get(id);
                var py=PythonCatalog.get(id);
                int sample=0;
                for (var ex:j.examples()) {
                    sample++;cases++;
                    var a=j.algorithm().run(ex.input());
                    var b=c.algorithm().run(ex.input());
                    var p=py.algorithm().run(ex.input());
                    if(!a.result().equals(ex.expected())||!a.result().equals(b.result())||a.size()!=b.size()
                            ||!a.result().equals(p.result())||a.size()!=p.size())
                        throw new AssertionError(id+" #"+sample);
                    for(int i=0;i<a.size();i++) {
                        var f=a.at(i); var g=b.at(i);
                        if(f.op()!=g.op()||f.op()!=p.at(i).op()) throw new AssertionError(id+" #"+sample+" step "+i);
                        steps++;
                        out.println(id+"\t"+sample+"\t"+f.number()+"\t"+f.op()+"\t"+f.line()+"\t"+g.line()+"\t"+p.at(i).line());
                    }
                }
                out.flush();
                if(out.checkError()) throw new java.io.IOException("Cannot write reference frame index");
            }
        }
        System.out.println("Courses "+order.size()+", cases "+cases+", steps "+steps);
    }
}
