package cn.algostudio.library;
import cn.algostudio.core.*;
import java.util.*;
import java.nio.file.*;
import com.google.gson.*;

/** Export the same lesson, source map and frame objects used by the desktop application. */
public final class RecordedLessons {
    static final Gson gson=new GsonBuilder().disableHtmlEscaping().create();
    static Path boards;
    static int cases=0,steps=0,lessons=0;
    static Map<String,Object> map(Object... keys){
        var out=new LinkedHashMap<String,Object>();
        for(int i=0;i<keys.length;i+=2)out.put((String)keys[i],keys[i+1]);
        return out;
    }
    static Object export(String id)throws Exception {
        var l=Catalog.get(id);var q=Question.of(id);
        List<Map<String,Object>> pages=new ArrayList<>();
        for(var lang:Language.values()){
            var src=Catalog.get(id,lang);
            pages.add(map("code",src.solution(),"notes",new TreeMap<>(src.notes()),"format",src.format(),
                "pre",src.prerequisite(),"idea",src.principle(),"proof",src.proof(),
                "time",src.time(),"space",src.space(),"trap",src.mistakes(),"variables",src.variables(),
                "invariant",src.invariant(),"pitch",src.pitch(),"boundary",src.boundary()));
        }
        var all=new ArrayList<>();
        var drawings=new ArrayList<>();
        for(var example:l.examples()){
            var trace=l.algorithm().run(example.input());
            if(!trace.result().equals(example.expected()))throw new AssertionError(id);
            var sequence=new ArrayList<>();
            var deck=new BoardData();
            for(int j=0;j<trace.size();j++){
                var pos=CppCatalog.sourcePosition(id,trace,j);var f=trace.at(j);
                deck.add(f);
                var text=new StringBuilder();
                int pythonReturn=-1;
                for(var pair:f.vars().entrySet()){
                    if(!text.isEmpty())text.append("   ·   ");
                    String v=pair.getValue();
                    if(v.codePointCount(0,v.length())>120)v=v.substring(0,v.offsetByCodePoints(0,119))+"…";
                    text.append(pair.getKey()).append(" = ");
                    // Match StudyView.displayVariable. Never rewrite values in the learner's input.
                    if(pair.getKey().startsWith("返回 · ") && v.equals("void")) {
                        if(pythonReturn>=0)throw new AssertionError("multiple return entries");
                        pythonReturn=text.length();
                    }
                    text.append(v);
                    if(text.length()>320){text.append(" …");break;}
                }
                sequence.add(pythonReturn<0 ?
                    List.of(pos.javaLine(),pos.cppLine(),pos.pythonLine(),f.op().ordinal(),text.toString()):
                    List.of(pos.javaLine(),pos.cppLine(),pos.pythonLine(),f.op().ordinal(),text.toString(),pythonReturn));
                steps++;
            }
            all.add(map("in",example.input(),"out",example.expected(),"trace",sequence));
            drawings.add(deck.finish());
            cases++;
        }
        Files.writeString(boards.resolve(id+".json"),gson.toJson(drawings));
        lessons++;
        if(lessons%200==0)System.out.println(lessons+" lessons, "+cases+" samples, "+steps+" steps");
        var result=map("id",id,"caption",l.name(),"body",q.body(),"limits",q.constraints(),"first",q.exampleNote(),
            "scene",l.scenario(),"sources",pages,"samples",all);
        Tutorial.of(id).ifPresent(t->result.put("article",List.of(t.caption(),t.url(),t.title())));
        q.companionSql().ifPresent(s->result.put("sql",s));q.sqlNotice().ifPresent(s->result.put("notice",s));
        return result;
    }
    public static void main(String[] args)throws Exception{
        Path root=Path.of(args[0]);var index=new ArrayList<>();
        boards=Files.createDirectories(root.resolve("boards"));
        for(var lesson:Catalog.all()){
            String id=lesson.id();var ct=CodeTop.forProblem(id).orElse(null);
            if(ct!=null&&!ct.preferred(id))continue;
            var prob=Problem.of(lesson);var q=Question.of(id);
            var ids=ct==null?List.of(id):ct.methods().stream().map(CodeTop.Method::id).toList();
            var methods=new ArrayList<>();
            for(String k:ids)methods.add(export(k));
            var d=map("title",q.title(),"rank",ct==null?0:ct.rank(),"ref",prob.code(),"slug",prob.slug(),"related",prob.related(),
                "source",ct==null?"":ct.sourceTitle(),"level",q.difficulty(),"frequency",ct==null?0:ct.frequency(),
                "topic",ct==null?lesson.topics().split(",")[0]:ct.category(),"ids",ids,"names",ct==null?List.of("独立课例"):ct.methods().stream().map(CodeTop.Method::name).toList(),
                "sql",q.companionSql().isPresent());
            index.add(d);
            var payload=map("methods",methods,"badge",CodeTopFrequency.of(id).heading(),"detail",CodeTopFrequency.of(id).detail(),"rationale",ct==null?"":ct.rationale());
            Files.writeString(root.resolve(id+".json"),gson.toJson(payload));
        }
        if(index.size()!=1193||lessons!=2470||cases!=12921||steps!=940142)throw new AssertionError("incomplete");
        Files.writeString(root.resolve("index.json"),gson.toJson(map("catalog",index,"stride",BoardData.STRIDE,"kinds",Board.Kind.values(),"shapes",Board.Shape.values(),"marks",Board.Mark.values(),"ops",Arrays.stream(Op.values()).map(x->x.label).toList())));
        System.out.println("PASS "+index.size()+" entries "+lessons+" lessons "+cases+" inputs "+steps+" steps");
    }
}
