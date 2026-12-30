package cn.algostudio.desktop;

import com.google.gson.Gson;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.*;
import java.util.stream.Collectors;

/** Teaching snapshots are part of the app. Opening a lesson never connects to a database or launches user code. */
record InterviewLesson(String id, String title, String priority, String topic, String frequency,
                       String prompt, String idea, String code, String output, List<Step> steps,
                       List<Note> notes, List<Note> recall, List<List<Grid>> sources, List<String> related) {
    record Note(String title,String body) {}
    record Grid(String name,List<String> columns,List<List<String>> rows) {
        String tsv() {
            return String.join("\t",columns)+"\n"+rows.stream().map(r->String.join("\t",r)).collect(Collectors.joining("\n"));
        }
    }
    record Card(String value,String detail,boolean active) {}
    record Picture(String caption,List<Card> cards) {}
    record Step(int line,String title,String text,String state,List<Grid> grids,Picture picture) {
        Grid grid(int sample){return grids.isEmpty()?null:grids.get(Math.min(sample,grids.size()-1));}
    }
    enum Track {
        BACKEND("后端手写","Java 后端手写"), QUERY("查询","SQL 查询"), TRANSACTION("事务","事务与更新"), ORAL("追问","SQL 面试追问");
        final String tab, name;
        Track(String tab,String name){this.tab=tab;this.name=name;}
    }
    Track track(){
        return switch(id.charAt(0)){
            case 'b' -> Track.BACKEND;
            case 'q' -> Track.QUERY;
            case 'p' -> Track.TRANSACTION;
            case 'o' -> Track.ORAL;
            default -> throw new IllegalArgumentException(id);
        };
    }
    String number(){return id.substring(1);}
    boolean sql(){return track()!=Track.BACKEND;}
    String fileName(){return sql()?id+".sql":"Main.java";}
    String language(){return sql()?"MySQL 8":"Java 8+";}
    boolean matches(String search){
        if(search.isBlank())return true;
        String compact=search.strip().toLowerCase(Locale.ROOT).replaceAll("\\s+","");
        if(compact.matches("[0-9]{1,2}"))return Integer.parseInt(compact)==Integer.parseInt(number());
        return String.join(" ",id,title,priority,topic,prompt,idea,code).toLowerCase(Locale.ROOT)
                .replaceAll("\\s+","").contains(compact);
    }
    int stepForLine(int line,int current){
        // An example may visit a statement a second time. Repeated clicks cycle through its explanations.
        int best=0,dist=Integer.MAX_VALUE;
        for(int offset=1;offset<=steps.size();offset++){
            int index=(current+offset)%steps.size();
            int delta=Math.abs(steps.get(index).line()-line);
            if(delta<dist){best=index;dist=delta;}
        }
        return best;
    }
    private static final class Catalog {
        static final List<InterviewLesson> ALL=read();
        static final Map<String,InterviewLesson> INDEX=ALL.stream().collect(Collectors.toUnmodifiableMap(InterviewLesson::id,x->x));
        static List<InterviewLesson> read(){
            try(var stream=Objects.requireNonNull(InterviewLesson.class.getResourceAsStream("/interview.json"));
                var reader=new InputStreamReader(stream,StandardCharsets.UTF_8)){
                return List.of(new Gson().fromJson(reader,InterviewLesson[].class));
            }catch(IOException ex){throw new UncheckedIOException(ex);}
        }
    }
    static List<InterviewLesson> all(){return Catalog.ALL;}
    static InterviewLesson find(String id){return Catalog.INDEX.get(id);}
}
