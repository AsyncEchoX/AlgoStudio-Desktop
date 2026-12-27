package cn.algostudio.library;

import java.nio.file.*;
import java.nio.charset.StandardCharsets;
import java.util.*;

/**
 * One native binary, with a separate namespace per course. Each namespace is built
 * from the actual exported source. Only identical input helper blocks are shared.
 */
public final class CppBuild {
    private CppBuild(){}
    public static void main(String[] args)throws Exception {
        Path dest=Path.of(args[0]);Files.createDirectories(dest.getParent());
        var out=new StringBuilder("#include <bits/stdc++.h>\nusing namespace std;\n");
        var dispatch=new StringBuilder("int main(int argc, char** argv) {\n    if (argc != 2) return 2;\n    string id(argv[1]);\n");
        var helpers=new LinkedHashMap<String,String>();
        int count=0;
        for(var lesson:Catalog.all()){
            String id=lesson.id();
            var cpp=CppCatalog.get(id);
            var unit=CppCatalog.unit(id);
            String acm=cpp.acm();
            int adapter=acm.indexOf("auto solve(In& in, Solution& s) {",cpp.solution().length());
            String common=acm.substring(cpp.solution().length(),adapter).strip();
            if(!helpers.containsKey(common)){
                String name="io_"+helpers.size();helpers.put(common,name);
                out.append("namespace ").append(name).append(" {\n").append(common).append("\n}\n");
            }
            String ns="lesson_"+id.replace('-','_');
            String entry=acm.substring(adapter).replace("int main() {","int execute() {");
            entry=entry.substring(0,entry.lastIndexOf('}'))+"    return 0;\n}\n";
            out.append("namespace ").append(ns).append(" {\nusing namespace ").append(helpers.get(common))
                .append(";\n#line 4 \"").append(id).append(".cpp\"\n").append(unit.body()).append("\n\n")
                .append(entry).append("}\n");
            dispatch.append("    if (id==\"").append(id).append("\") return ").append(ns).append("::execute();\n");
            count++;
        }
        if(count==0)throw new IllegalStateException("没有 C++ 课程");
        out.append(dispatch).append("    return 3;\n}\n");
        Files.writeString(dest,out,StandardCharsets.UTF_8);
        System.out.println("C++20 lessons: "+count+" / "+Catalog.all().size());
    }
}
