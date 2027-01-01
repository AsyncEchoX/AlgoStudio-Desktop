package cn.algostudio.desktop;

import cn.algostudio.core.PythonRuntime;
import com.google.gson.*;
import java.io.*;
import java.math.BigDecimal;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicBoolean;
import static java.nio.charset.StandardCharsets.UTF_8;

/** A submission uses two fresh in-memory databases in one disposable interpreter.
 * Only the input tables and the query go to the child. Expected values stay here. */
final class SqlJudge {
    private static final Gson JSON=new GsonBuilder().serializeNulls().disableHtmlEscaping().create();
    private static final BigDecimal EPSILON=new BigDecimal("0.000001");
    private static final int OUTPUT_LIMIT=1024*1024;
    static final int MAX_SQL=65536;
    record Input(String ddl,List<List<List<JsonElement>>> rows) {}
    record Task(List<String> tables,List<Table> expected) {}
    private record Samples(Map<String,Input> tables, Map<String,Task> queries) {}
    private record Request(Map<String,Input> tables,String sql) {}
    private record Reply(String kind,String message,Table table) {}

    private static final class Data {
        static final Samples SAMPLES=JSON.fromJson(resource("sql-samples.json"),Samples.class);
        static final String WORKER=resource("sql-worker.py");
        static String resource(String name) {
            try(var in=Objects.requireNonNull(SqlJudge.class.getResourceAsStream("/"+name))){
                return new String(in.readAllBytes(),UTF_8);
            }catch(IOException e){throw new UncheckedIOException(e);}
        }
    }
    static Task task(String id){return Objects.requireNonNull(Data.SAMPLES.queries.get(id),id);}
    static Input input(String name){return Objects.requireNonNull(Data.SAMPLES.tables.get(name),name);}

    record Table(List<String> cols,List<List<JsonElement>> rows) {
        int width(){return cols.size();}
        int height(){return rows.size();}
        // Java null is a missing cell. A SQL NULL is a present cell containing JsonNull.
        JsonElement value(int r,int c){
            return r<0||c<0||r>=height()||c>=width()?null:rows.get(r).get(c);
        }
        String tsv(){
            var out=new StringBuilder(String.join("\t",cols));
            for(var row:rows){
                out.append('\n');
                for(int c=0;c<row.size();c++){
                    if(c!=0)out.append('\t');
                    String cell=display(row.get(c));
                    if(cell.contains("\t")||cell.contains("\n")||cell.contains("\r")||cell.contains("\""))
                        out.append('"').append(cell.replace("\"","\"\"")).append('"');
                    else out.append(cell);
                }
            }
            return out.toString();
        }
    }
    record Difference(int row,int col,String description) {}
    record Case(Table actual,Table expected,String error,List<Difference> differences){
        boolean passed(){return error.isEmpty()&&differences.isEmpty();}
        String status(){return passed()?"通过":error.isEmpty()?"未通过":actual!=null?"超限":"出错";}
        String shape(){
            return actual==null?"":actual.height()+" 行 × "+actual.width()+" 列";
        }
        String detail(int index){
            if(!error.isEmpty())return error;
            if(differences.isEmpty())return shape()+"，内容和顺序与预期一致。";
            return differences.get(index).description();
        }
        boolean different(int row,int col){
            return actual!=null&&!equal(actual.value(row,col),expected.value(row,col));
        }
    }
    record Verdict(List<Case> cases) {
        int passed(){return (int)cases.stream().filter(Case::passed).count();}
        int firstFailure(){return cases.get(0).passed()&&!cases.get(1).passed()?1:0;}
    }

    static boolean equal(JsonElement actual,JsonElement expected){
        if(actual==null||expected==null)return actual==expected;
        if(actual.isJsonNull()||expected.isJsonNull())return actual.isJsonNull()&&expected.isJsonNull();
        var x=actual.getAsJsonPrimitive();
        var y=expected.getAsJsonPrimitive();
        if(x.isNumber()&&y.isNumber())
            return x.getAsBigDecimal().subtract(y.getAsBigDecimal()).abs().compareTo(EPSILON)<0;
        return x.isString()&&y.isString()&&x.getAsString().equals(y.getAsString());
    }
    static String display(JsonElement value){
        if(value==null)return "—";
        if(value.isJsonNull())return "NULL";
        return value.getAsString();
    }
    static String readable(JsonElement value){
        if(value==null)return "缺失";
        if(value.isJsonNull())return "NULL";
        String raw=value.getAsString().replace("\n","↵").replace("\r","").replace("\t","⇥");
        if(raw.length()>72)raw=raw.substring(0,70)+"…";
        return value.getAsJsonPrimitive().isString()?"“"+raw+"”":raw;
    }
    static Case compare(Table actual,Table expected){
        var differences=new ArrayList<Difference>();
        String hint=actual.width()<expected.width()?"少了":"多了";
        if(actual.width()!=expected.width()){
            int count=Math.abs(actual.width()-expected.width());
            differences.add(new Difference(-1,Math.min(actual.width(),expected.width()),
                    "实际 "+actual.width()+" 列，预期 "+expected.width()+" 列，"+hint+count+" 列。请检查 SELECT 列表。"));
        }
        int common=Math.min(actual.height(),expected.height());
        for(int r=0;r<common;r++){
            for(int c=0;c<Math.min(actual.width(),expected.width());c++){
                var x=actual.value(r,c);var y=expected.value(r,c);
                if(!equal(x,y))differences.add(new Difference(r,c,"第 "+(r+1)+" 行第 "+(c+1)+" 列（"+
                        expected.cols().get(c)+"）实际 "+readable(x)+"，预期 "+readable(y)+"。"));
            }
        }
        int extra=Math.abs(actual.height()-expected.height());
        if(extra>0)differences.add(new Difference(common,0,"实际 "+actual.height()+" 行，预期 "+expected.height()+
                " 行，"+(actual.height()<expected.height()?"少了":"多了")+extra+" 行。检查过滤条件、连接与分组。"));
        // Keep the positional verdict. When only order differs, tell the learner what to check.
        if(!differences.isEmpty()&&extra==0&&actual.width()==expected.width()&&sameRows(actual,expected)){
            var first=differences.getFirst();
            differences.set(0,new Difference(first.row,first.col,"行内容一致，顺序不同，请检查 ORDER BY。"+first.description));
        }
        return new Case(actual,expected,"",List.copyOf(differences));
    }
    private static boolean sameRows(Table actual,Table expected){
        boolean[] used=new boolean[expected.height()];
        for(int a=0;a<actual.height();a++){
            int match=-1;
            for(int r=0;r<used.length;r++){
                if(used[r])continue;
                int c=0;
                while(c<expected.width()&&equal(actual.value(a,c),expected.value(r,c)))c++;
                if(c==expected.width()){match=r;break;}
            }
            if(match<0)return false;
            used[match]=true;
        }
        return true;
    }

    private static String explanation(Reply reply){
        String message=Objects.toString(reply.message,"").strip();
        return switch(reply.kind){
            case "empty" -> "先输入查询语句，再运行判题。";
            case "readonly" -> "练习仅接受一条只读 SELECT 或 WITH 查询，只能读取本题的样例表。";
            case "function" -> "本题离线环境未开放此函数。请改用 SQLite 的查询函数。";
            case "timeout" -> "查询超过运行限制，已停止。请检查连接条件和递归终止条件。";
            case "size" -> "查询或结果过大。请减小表达式与单元格的长度，或减少返回的数据。";
            case "rows" -> "结果超过 200 行，仅显示前 200 行，本组未通过。请检查过滤或连接条件。";
            case "value" -> "结果含二进制或非有限数值，请返回文本、数值或 NULL。";
            case "sql" -> diagnose(message);
            default -> "离线引擎未能完成查询，请重试。";
        };
    }
    private static String diagnose(String message){
        String m=message.toLowerCase(Locale.ROOT);
        if(m.contains("one statement"))return "一次只能执行一条查询。请移除多余的语句。";
        String guide;
        if(m.contains("no such table"))guide="找不到表，请对照本题的输入表。";
        else if(m.contains("no such column"))guide="找不到字段，请核对列名和表别名。";
        else if(m.contains("ambiguous column"))guide="列名有歧义，请加上表名或别名。";
        else if(m.contains("no such function"))guide="函数不可用，请核对拼写或 SQLite 兼容性。";
        else if(m.contains("misuse of aggregate"))guide="聚合结果通常应在 HAVING 中筛选。";
        else if(m.contains("syntax error")||m.contains("incomplete input"))guide="SQL 语法有误，请检查关键字、逗号和括号。";
        else if(m.contains("variables")||m.contains("bindings"))guide="请直接写出样例条件，不能留参数占位符。";
        else guide="查询出错。";
        return guide+(message.isBlank()?"":"\n"+message);
    }
    private static Verdict failure(Task task,String message){
        return new Verdict(task.expected.stream().map(t->new Case(null,t,message,List.of())).toList());
    }

    /** A Run belongs to exactly one press of the run button. Cancellation never targets another job. */
    static final class Run {
        private final AtomicBoolean cancelled=new AtomicBoolean();
        private volatile Process process;

        void cancel(){
            cancelled.set(true);
            Process p=process;
            if(p!=null&&p.isAlive())p.destroyForcibly();
        }
        private void check(){
            if(cancelled.get()||Thread.currentThread().isInterrupted())throw new CancellationException();
        }
        Verdict execute(String id,String sql){
            return execute(task(id),Data.SAMPLES.tables,sql);
        }
        Verdict execute(Task task, Map<String,Input> inputs, String sql){
            check();
            if(sql==null||sql.isBlank())return failure(task,"先输入查询语句，再运行判题。");
            if(sql.length()>MAX_SQL||sql.getBytes(UTF_8).length>MAX_SQL)return failure(task,"SQL 不能超过 64 KiB。");
            if(!PythonRuntime.available())return failure(task,"找不到随应用提供的离线查询环境，请检查安装目录。");
            var allowed=new LinkedHashMap<String,Input>();
            for(String table:task.tables)allowed.put(table,Objects.requireNonNull(inputs.get(table),table));
            byte[] wire=JSON.toJson(new Request(allowed,sql)).getBytes(UTF_8);
            var bin=PythonRuntime.executable();
            var builder=new ProcessBuilder(bin.toString(),"-I","-B","-S","-X","utf8","-c",Data.WORKER)
                    .directory(bin.getParent().toFile()).redirectError(ProcessBuilder.Redirect.DISCARD);
            try{
                check();
                var p=builder.start();process=p;check();
                // Both input and output may exceed the platform pipe buffer. The deadline covers both.
                var pipe=new FutureTask<byte[]>(()->{
                    try(var stdin=p.getOutputStream()){stdin.write(wire);}
                    try(var stdout=p.getInputStream()){return stdout.readNBytes(OUTPUT_LIMIT+1);}
                });
                Thread.startVirtualThread(pipe);
                if(!p.waitFor(6,TimeUnit.SECONDS)){
                    p.destroyForcibly();
                    return failure(task,"运行超过 6 秒，已停止。请检查连接条件和递归终止条件。");
                }
                check();
                byte[] bytes=pipe.get(1,TimeUnit.SECONDS);
                if(bytes.length>OUTPUT_LIMIT)return failure(task,"结果过大，请减少查询返回的内容。");
                Reply[] replies=JSON.fromJson(new String(bytes,UTF_8),Reply[].class);
                if(p.exitValue()!=0||replies==null||replies.length!=2)throw new IOException();
                var cases=new ArrayList<Case>(2);
                for(int i=0;i<2;i++){
                    Reply result=replies[i];var expected=task.expected.get(i);
                    if(result==null||result.kind==null)throw new IOException();
                    if(result.kind.equals("ok")&&result.table!=null)cases.add(compare(result.table,expected));
                    else cases.add(new Case(result.table,expected,explanation(result),List.of()));
                }
                return new Verdict(List.copyOf(cases));
            }catch(InterruptedException e){
                Thread.currentThread().interrupt();throw new CancellationException();
            }catch(IOException|ExecutionException|TimeoutException|JsonParseException ex){
                check();
                return failure(task,"无法启动或读取离线 SQL 引擎，请检查应用安装是否完整。");
            }finally{
                Process p=process;
                if(p!=null&&p.isAlive())p.destroyForcibly();
                process=null;
            }
        }
    }
    private SqlJudge(){}
}
