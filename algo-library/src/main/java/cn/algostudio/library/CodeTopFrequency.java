package cn.algostudio.library;

import java.util.*;

/** A count is attached to a specific question in the unfiltered CodeTop snapshot.
 * The separate Top 500 index remains the authority on multi-solution membership. */
public record CodeTopFrequency(Kind kind, String key, OptionalInt rank, OptionalInt frequency, String sourceTitle) {
    public enum Kind { TOP, DIRECT, RELATED, UNLISTED }
    private static final Map<String,CodeTopFrequency> BY_ID = load();

    public static CodeTopFrequency of(String lessonId) {
        return Objects.requireNonNull(BY_ID.get(lessonId), lessonId);
    }
    public boolean direct() { return kind==Kind.TOP || kind==Kind.DIRECT; }
    public String badge() {
        return switch(kind) {
            case UNLISTED -> "CT 未收录";
            case RELATED -> "关联 CT · "+frequency.getAsInt()+" 次";
            default -> "CT "+rank.getAsInt()+" · "+frequency.getAsInt()+" 次";
        };
    }
    public String heading() {
        return switch(kind) {
            case UNLISTED -> "CodeTop 未收录";
            case RELATED -> "关联题 CodeTop · "+frequency.getAsInt()+" 次";
            default -> "CodeTop 第 "+rank.getAsInt()+" 名 · "+frequency.getAsInt()+" 次";
        };
    }
    public String detail() {
        return switch(kind) {
            case UNLISTED -> "本课和力扣 "+key+" 均未在本次总榜中查到，频度未知。";
            case RELATED -> "次数来自关联题「"+sourceTitle+"」（第 "+rank.getAsInt()+" 名），本课没有独立排名。";
            default -> "榜单题名 · "+sourceTitle+"（"+key+"）";
        };
    }
    public String description() {
        return heading()+" · "+CodeTop.DATE+" 快照\n"+detail();
    }
    /** Keep associated exercises and unavailable counts separate from directly attributed counts. */
    public int order() {
        return (direct()?0:kind==Kind.RELATED?1:2)*10_000 + rank.orElse(0);
    }
    private static Map<String,CodeTopFrequency> load() {
        Map<String,CodeTopFrequency> index = new HashMap<>();
        Map<Integer,CodeTopFrequency> ranked = new TreeMap<>();
        Map<String,Integer> keys = new HashMap<>();
        for(var item:CodeTop.all()) {
            var record = new CodeTopFrequency(Kind.TOP,item.key(),OptionalInt.of(item.rank()),
                    OptionalInt.of(item.frequency()),item.sourceTitle());
            for(var m:item.methods())index.put(m.id(),record);
            ranked.put(item.rank(),record);
            keys.put(item.key(),item.rank());
        }
        for(String line:Catalog.read("codetop-extra.tsv").lines().toList()) {
            if(line.isBlank())continue;
            String[] f=line.split("\t",-1);
            if(f.length!=6)throw new IllegalStateException("CodeTop 扩展表列数错误");
            String id=f[0],key=f[2];
            Kind kind=Kind.valueOf(f[1]);
            var problem=Problem.of(Catalog.get(id));
            String expected=switch(id) {
                case "heap-sort" -> "补充题6";
                case "merge" -> "补充题5";
                // Edge-list components match 323. The matrix variant 547 is a separate practice link.
                case "union-find" -> "323";
                default -> problem.code();
            };
            boolean absent=kind==Kind.UNLISTED;
            if(kind==Kind.TOP || !key.equals(expected) || kind==Kind.RELATED&&!problem.related()
                    || absent&&!(f[3].equals("-")&&f[4].equals("-")&&f[5].equals("-")))
                throw new IllegalStateException("CodeTop 题号或状态不匹配 "+id);
            var record=new CodeTopFrequency(kind,key,absent?OptionalInt.empty():OptionalInt.of(Integer.parseInt(f[3])),
                    absent?OptionalInt.empty():OptionalInt.of(Integer.parseInt(f[4])),absent?"":f[5]);
            if(index.putIfAbsent(id,record)!=null)throw new IllegalStateException("CodeTop 重复课程 "+id);
            if(absent)continue;
            int rank=record.rank().getAsInt();
            var existing=ranked.putIfAbsent(rank,record);
            Integer oldRank=keys.putIfAbsent(key,rank);
            if(rank<1 || kind==Kind.DIRECT&&rank<=CodeTop.LIMIT || record.frequency().getAsInt()<1
                    || f[5].isBlank() || f[5].equals("-") || oldRank!=null&&oldRank!=rank
                    || existing!=null&&(!existing.key().equals(key)||!existing.frequency().equals(record.frequency())
                            || !existing.sourceTitle().equals(f[5])))
                throw new IllegalStateException("CodeTop 题名、名次或频度冲突 "+id);
        }
        int last=Integer.MAX_VALUE;
        for(var row:ranked.values()) {
            if(row.frequency().getAsInt()>last)throw new IllegalStateException("CodeTop 频度顺序错误 "+row.key());
            last=row.frequency().getAsInt();
        }
        if(index.size()!=Catalog.all().size())throw new IllegalStateException("有课程缺少 CodeTop 频度标记");
        return Map.copyOf(index);
    }
}
