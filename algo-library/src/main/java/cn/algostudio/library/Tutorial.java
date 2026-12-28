package cn.algostudio.library;

import java.net.URI;
import java.util.*;
import java.util.regex.Pattern;

/** Curated links only. Course materials and learner data stay offline. */
public record Tutorial(Kind kind, String title, String path) {
    public enum Kind {
        PROBLEM("题解"), TOPIC("专题"), RELATED("关联题");
        private final String label;
        Kind(String text){label=text;}
        public String label(){return label;}
    }
    private static final Pattern ARTICLE=Pattern.compile(
        "/(?:algo/[a-z-]+|hot100)/[a-z0-9][a-z0-9.-]*\\.html(?:#[\\p{L}\\p{N}_-]+)?");
    private static final Map<String,Tutorial> LINKS=load();

    public Tutorial {
        Objects.requireNonNull(kind);
        if(title.isBlank() || path.contains("..") || !ARTICLE.matcher(path).matches())
            throw new IllegalArgumentException("无效的代码随想录文章");
    }
    public static Optional<Tutorial> of(String lessonId){
        Tutorial exact=LINKS.get(lessonId);
        if(exact!=null)return Optional.of(exact);
        return CodeTop.forProblem(lessonId).map(e->LINKS.get(e.lessonId()));
    }
    public String url(){return URI.create("https://programmercarl.com"+path).toASCIIString();}
    public String caption(){return "代码随想录 · "+kind.label();}
    public String description(){
        return caption()+" · "+title+"\n"+switch(kind){
            case PROBLEM -> "同一道题，文章的解法和当前演示可能不同。";
            case TOPIC -> "讲解本课的知识点，示例和输入范围可能不同。";
            case RELATED -> "延伸阅读，关联题和当前练习的要求有差异。";
        };
    }
    private static Map<String,Tutorial> load(){
        var map=new HashMap<String,Tutorial>();
        for(String line:Catalog.read("tutorials.tsv").lines().toList()){
            if(line.isBlank())continue;
            var row=line.split("\t",-1);
            if(row.length!=4)throw new IllegalStateException("代码随想录索引列数错误");
            String id=Catalog.get(row[0]).id();
            if(map.putIfAbsent(id,new Tutorial(Kind.valueOf(row[1]),row[2],row[3]))!=null)
                throw new IllegalStateException("重复的文章索引 "+id);
        }
        return Map.copyOf(map);
    }
}
