package cn.algostudio.desktop;

import com.google.gson.*;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;

/** Exercise the actual bundled runtime without ever opening a learner profile. */
public final class SqlJudgeAudit {
    private static int checks;
    private static void check(boolean condition,String point){
        checks++;
        if(!condition)throw new AssertionError(point);
    }
    private static SqlJudge.Verdict execute(String id,String statement){
        var result=new SqlJudge.Run().execute(id,statement);
        check(result.cases().size()==2,id+" missing sample");
        return result;
    }
    private static void expectError(String statement,String keyword){
        var result=execute("q01",statement);
        for(var part:result.cases()){
            check(!part.passed()&&part.error().contains(keyword),"expected "+keyword+" for "+statement.substring(0,Math.min(35,statement.length()))+" got "+part.error());
        }
    }
    private static void compareValues(){
        var nil=JsonNull.INSTANCE;
        var one=new JsonPrimitive(1);
        check(!SqlJudge.equal(nil,null),"missing vs null");
        check(!SqlJudge.equal(nil,new JsonPrimitive("NULL")),"null vs text");
        check(!SqlJudge.equal(one,new JsonPrimitive("1")),"number vs text");
        check(SqlJudge.equal(nil,nil),"null match");
        check(SqlJudge.equal(one,new JsonPrimitive(1.000000999)),"numeric tolerance");
        check(!SqlJudge.equal(one,new JsonPrimitive(1.000001)),"strict boundary");
        check(!SqlJudge.equal(one,new JsonPrimitive(0.999999)),"strict negative boundary");
        var expected=SqlJudge.task("q01").expected().getFirst();
        check(SqlJudge.compare(new SqlJudge.Table(List.of("x","y","z"),expected.rows()),expected).passed(),"column aliases");
        var reverse=new ArrayList<>(expected.rows());Collections.reverse(reverse);
        var reordered=SqlJudge.compare(new SqlJudge.Table(expected.cols(),reverse),expected);
        check(!reordered.passed()&&reordered.detail(0).contains("ORDER BY"),"row order");
        reverse.set(0,reverse.get(1));
        var repeated=SqlJudge.compare(new SqlJudge.Table(expected.cols(),reverse),expected);
        check(!repeated.passed()&&!repeated.detail(0).contains("ORDER BY"),"duplicate row is not just order");
        var fewer=new ArrayList<>(expected.rows());fewer.removeLast();
        var missing=SqlJudge.compare(new SqlJudge.Table(expected.cols(),fewer),expected);
        check(!missing.passed()&&missing.differences().getFirst().row()==fewer.size(),"missing last");
        var many=new ArrayList<>(expected.rows());many.add(many.getLast());
        var extra=SqlJudge.compare(new SqlJudge.Table(expected.cols(),many),expected);
        check(!extra.passed()&&extra.different(expected.height(),1),"unexpected duplicate");
        var empty=new SqlJudge.Table(List.of("x"),List.of());
        check(!SqlJudge.compare(empty,new SqlJudge.Table(List.of("x","y"),List.of())).passed(),"column count with no rows");
    }
    public static void main(String[] args)throws Exception{
        Path path=Path.of(args[0]).toAbsolutePath();
        Files.createDirectories(path.getParent());
        var log=new StringBuilder("id\tcase\tinput_tables\trows\tcols\tstatus\n");
        var lessons=InterviewLesson.all().stream().filter(q->q.track()==InterviewLesson.Track.QUERY).toList();
        check(lessons.size()==26,"query count");
        compareValues();
        for(var item:lessons){
            var id=item.id();var task=SqlJudge.task(id);
            var verdict=execute(id,item.code());
            for(int k=0;k<2;k++){
                var c=verdict.cases().get(k);
                String point=id+" sample "+k;
                check(c.passed(),point+" "+c.detail(0));
                check(c.actual().cols().equals(c.expected().cols()),point+" aliases");
                var lesson=item.steps().getLast().grid(k);
                check(c.actual().cols().equals(lesson.columns())&&c.actual().height()==lesson.rows().size(),point+" walkthrough");
                for(int row=0;row<lesson.rows().size();row++)for(int col=0;col<lesson.columns().size();col++){
                    var v=c.expected().value(row,col);
                    var text=lesson.rows().get(row).get(col);
                    check(v.isJsonNull()?text.equals("NULL"):v.getAsJsonPrimitive().isNumber()?
                            SqlJudge.equal(v,JsonParser.parseString(text)):v.getAsString().equals(text),point+" mismatch with article");
                }
                for(int j=0;j<task.tables().size();j++){
                    var table=SqlJudge.input(task.tables().get(j));
                    var source=item.sources().get(j).get(k);
                    check(table.rows().get(k).stream().map(row->row.stream().map(SqlJudge::display).toList()).toList().equals(source.rows()),point+" inputs");
                }
                log.append(id+"\t"+(k==0?"A":"B")+"\t"+task.tables().size()+"\t"+c.actual().height()+"\t"+c.actual().width()+"\tPASS\n");
            }
            if(Integer.parseInt(item.number())%5==0)System.out.println("Checked "+id);
        }
        var answer=InterviewLesson.find("q01").code();
        var partially=execute("q01","/* different solution */\n-- try\n"+answer.replace("IS NOT NULL","IS NOT NULL AND s.student_id <> 8"));
        check(partially.passed()==1&&partially.firstFailure()==1,"A passes, B fails");
        var other=execute("q01","WITH a AS (SELECT * FROM scores WHERE score IS NOT NULL) SELECT student_id k, student_name n, SUM(score) x FROM students JOIN a USING(student_id) GROUP BY 1,2 ORDER BY 3 DESC,1; -- aliases");
        check(other.passed()==2,"alternative CTE solution "+other.cases().getFirst().detail(0));
        check(execute("q01","SELECT NULL,'NULL',';--' AS note").cases().getFirst().actual().height()==1,"quoted text");
        check(execute("q01","SELECT * FROM scores WHERE 1=0").cases().getFirst().actual().height()==0,"empty result");
        check(execute("q01","SELECT * FROM scores a,scores b").cases().getFirst().actual().height()==200,"row limit");
        expectError("","先输入");
        expectError("select "+" ".repeat(65536),"64 KiB");
        expectError("select * from unknown","找不到表");
        expectError("select x from scores","找不到字段");
        expectError("select * from orders","找不到表");
        expectError("select from scores","语法");
        expectError("select 1; select 2","一条");
        expectError("update scores set score=5","只读");
        expectError("/* note */ with src as (select 1) delete from scores","只读");
        expectError("PRAGMA database_list","只读");
        expectError("SELECT * FROM sqlite_schema","只读");
        expectError("SELECT * FROM pragma_table_info('scores')","只读");
        expectError("SELECT zeroblob(9000000)","过大");
        expectError("WITH RECURSIVE r(n) AS (SELECT 1 UNION ALL SELECT n+1 FROM r) SELECT sum(n) FROM r","限制");
        var stopped=new SqlJudge.Run();stopped.cancel();
        try{stopped.execute("q01",answer);throw new AssertionError("cancel not honored");}
        catch(CancellationException ok){}
        check(execute("q01",answer).passed()==2,"isolated retry");
        Files.writeString(path,log);
        System.out.println("PASS SQL 26 x 2, typed results, aliases, partial success, ordering, read-only limits, cancellation. Checks "+checks);
    }
}
