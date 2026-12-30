package cn.algostudio.library;

import java.util.*;
import java.util.regex.Pattern;
import java.util.stream.Stream;

/** Dated public inventory. A catalogue entry may have no local course. */
public final class LeetCode {
    public static final String DATE = "2026-12-30";
    public enum Section {
        Algorithms("算法"), Database("数据库 / SQL"), LCCI("面试题"), JavaScript("JavaScript"),
        pandas("pandas"), Concurrency("并发"), Shell("Shell");
        private final String caption;
        Section(String caption){ this.caption=caption; }
        @Override public String toString(){return caption;}
    }
    public record Item(int id, String code, String slug, Section section, int difficulty, boolean paid,
                       String title, String name, List<String> topics) {
        public String level(){return List.of("简单","中等","困难").get(difficulty-1);}
        public String url(){return "https://leetcode.cn/problems/"+slug+"/";}
        public boolean database(){return section==Section.Database;}
        public List<CodeTop.Entry> ranked(){return INDEX.ranked().getOrDefault(slug,List.of());}
        public List<CodeTop.Method> methods(){return INDEX.bySlug().getOrDefault(slug,List.of());}
        public boolean playable(){return !methods().isEmpty();}
        public String category(){
            if(!ranked().isEmpty())return ranked().getFirst().category();
            return playable()?INDEX.byLesson().get(methods().getFirst().id()).category():"";
        }
        public boolean inTop(int limit){return limit==0 || ranked().stream().anyMatch(e->e.rank()<=limit);}
    }
    public record Supplement(Item item, String lessonId, String category, String rationale,
                             List<CodeTop.Method> methods) implements LessonGroup {
        @Override public String title(){return item.title();}
        @Override public String heading(){return "力扣 "+item.code()+" · "+item.section();}
        @Override public int difficulty(){return item.difficulty();}
    }
    private record Index(List<Item> items, Map<String,Item> codes, Map<String,Item> slugs,
                         Map<String,List<CodeTop.Entry>> ranked, Map<String,List<CodeTop.Method>> bySlug,
                         List<Supplement> extras, Map<String,Supplement> byLesson, Map<String,String> keywords) {}
    private static final Pattern CODE=Pattern.compile("(?:#|lc|力扣)?([1-9][0-9]*|lc[rps][0-9]+|面试题[0-9]+\\.[0-9]+)");
    private static final Pattern RANK=Pattern.compile("(?:ct|codetop|排名)([1-9][0-9]*)");
    private static final Index INDEX=load();
    private LeetCode(){}
    public static List<Item> all(){return INDEX.items();}
    public static Optional<Item> byCode(String code){return Optional.ofNullable(INDEX.codes().get(normal(code)));}
    public static Optional<Item> bySlug(String slug){return Optional.ofNullable(INDEX.slugs().get(slug));}
    public static List<Supplement> supplements(){return INDEX.extras();}
    public static Supplement supplement(String id){return INDEX.byLesson().get(id);}

    private static String normal(String text){
        return text.strip().toLowerCase(Locale.ROOT).replace(" ","").replace("　","");
    }
    public static Stream<Item> search(String text){
        String key=normal(text);
        if(key.isEmpty())return all().stream();
        var number=CODE.matcher(key);
        if(number.matches())return byCode(number.group(1)).stream();
        var ct=RANK.matcher(key);
        if(ct.matches())return all().stream().filter(e->e.ranked().stream()
            .anyMatch(r->Integer.toString(r.rank()).equals(ct.group(1))));
        if(key.equals("sql"))return all().stream().filter(Item::database);
        String[] terms=text.strip().toLowerCase(Locale.ROOT).split("[\\s　]+");
        return all().stream().filter(e->{
            String hay=INDEX.keywords().get(e.slug());
            for(String term:terms)if(!hay.contains(term))return false;
            return true;
        });
    }
    private static void require(boolean valid,String code){
        if(!valid)throw new IllegalStateException("力扣题库索引不一致 "+code);
    }
    private static List<String[]> rows(String file,String header) {
        var lines=Catalog.read("leetcode/"+file+".tsv").lines().toList();
        require(!lines.isEmpty()&&lines.getFirst().equals(header),file);
        int width=header.split("\t").length;
        return lines.stream().skip(1).map(line->{
            var f=line.split("\t",-1);
            require(f.length==width&&Arrays.stream(f).noneMatch(String::isBlank),line);
            return f;
        }).toList();
    }
    private static Index load(){
        var codes=new LinkedHashMap<String,Item>();
        var slugs=new HashMap<String,Item>();
        var ids=new HashSet<Integer>();
        for(String[] f:rows("catalog-20261230","qid\tcode\tslug\tcategory\tdifficulty\tpaid\ttitle\tname\ttopics")){
            var e=new Item(Integer.parseInt(f[0]),f[1],f[2],Section.valueOf(f[3]),Integer.parseInt(f[4]),
                    f[5].equals("1"),f[6],f[7],f[8].equals("-")?List.of():List.of(f[8].split("\\|")));
            require(e.id()>0 && ids.add(e.id()) && CODE.matcher(normal(e.code())).matches()
                    && e.slug().matches("[A-Za-z0-9]+(-[A-Za-z0-9]+)*") && f[5].matches("[01]")
                    && e.difficulty()>=1 && e.difficulty()<=3 && codes.put(normal(e.code()),e)==null
                    && slugs.put(e.slug(),e)==null,e.code());
        }
        var ranks=new HashMap<String,List<CodeTop.Entry>>();
        var bySlug=new HashMap<String,List<CodeTop.Method>>();
        var matches=new HashMap<String,List<CodeTop.Entry>>();
        // Several CodeTop entries teach sorting. Prefer the numbered entry, retain all ranks.
        for(var entry:CodeTop.all()){
            for(var m:entry.methods()){
                var p=Problem.of(m.lesson());
                if(!p.related()){
                    matches.computeIfAbsent(p.slug(),k->new ArrayList<>()).add(entry);
                    break;
                }
            }
        }
        for(var pair:matches.entrySet()){
            String slug=pair.getKey();
            Item item=Objects.requireNonNull(slugs.get(slug),slug);
            var groups=pair.getValue();
            groups.sort(Comparator.comparing((CodeTop.Entry e)->!e.key().equals(item.code()))
                    .thenComparingInt(CodeTop.Entry::rank));
            var methods=groups.stream().flatMap(e->e.methods().stream()).filter(m->!Problem.of(m.lesson()).related()).toList();
            for(var m:methods)require(Problem.of(m.lesson()).code().equals(item.code()),m.id());
            bySlug.put(slug,methods);
            ranks.put(slug,List.copyOf(groups));
        }
        Map<String,List<String[]>> records=new LinkedHashMap<>();
        for(var f:rows("methods","code\tlesson\tmethod\tcategory\trationale"))
            records.computeIfAbsent(f[0],k->new ArrayList<>()).add(f);
        var extra=new ArrayList<Supplement>();
        var lessons=new LinkedHashMap<String,Supplement>();
        for(var g:records.entrySet()){
            var item=Objects.requireNonNull(codes.get(normal(g.getKey())),g.getKey());
            var first=g.getValue().getFirst();
            require(!bySlug.containsKey(item.slug()) && g.getValue().size()>=2
                    && !first[3].equals("-") && first[4].length()>=20,first[0]);
            var methods=g.getValue().stream().map(f->new CodeTop.Method(f[1],f[2])).toList();
            var group=new Supplement(item,first[1],first[3],first[4],methods);
            var labels=new HashSet<String>();
            for(var m:methods){
                var target=Problem.of(m.lesson());
                require(!target.related() && target.slug().equals(item.slug()) && m.lesson().difficulty()==item.difficulty()
                        && m.id().matches("lc[0-9a-z-]+") && labels.add(m.name()) && lessons.put(m.id(),group)==null,m.id());
            }
            extra.add(group);
            bySlug.put(item.slug(),methods);
        }
        var search=new HashMap<String,String>();
        for(var item:codes.values()){
            var b=new StringBuilder(item.code()).append(' ').append(item.title()).append(' ').append(item.name())
                .append(' ').append(item.slug()).append(' ').append(item.section()).append(' ').append(String.join(" ",item.topics()));
            for(var group:ranks.getOrDefault(item.slug(),List.of()))
                b.append(' ').append(group.category()).append(' ').append(group.title()).append(' ').append(group.sourceTitle());
            for(var m:bySlug.getOrDefault(item.slug(),List.of())){
                b.append(' ').append(m.name()).append(' ').append(m.id());
                if(lessons.containsKey(m.id()))b.append(' ').append(lessons.get(m.id()).category());
            }
            search.put(item.slug(),normal(b.toString()));
        }
        return new Index(List.copyOf(codes.values()),Map.copyOf(codes),Map.copyOf(slugs),Map.copyOf(ranks),
                Map.copyOf(bySlug),List.copyOf(extra),Map.copyOf(lessons),Map.copyOf(search));
    }
}
