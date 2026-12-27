package cn.algostudio.desktop;

import cn.algostudio.core.*;
import cn.algostudio.debugger.*;
import javafx.application.Platform;
import javafx.geometry.*;
import javafx.scene.control.*;
import javafx.scene.layout.*;
import java.util.*;
import java.util.concurrent.Future;
import static cn.algostudio.desktop.Fx.*;

/** Trusted local exercises. No reference implementation is injected into a learner's answer. */
final class Practice extends BorderPane {
    private static final String EMPTY="""
            import java.io.*;
            import java.util.*;

            public class Main {
                public static void main(String[] args) throws Exception {
                    BufferedReader in = new BufferedReader(
                        new InputStreamReader(System.in));
                    PrintWriter out = new PrintWriter(System.out);
                    // 按左侧格式读取输入，示例读取一行
                    StringTokenizer tokens = new StringTokenizer(in.readLine());
                    // 在这里实现解法，并用 out.println 输出结果
                    out.flush();
                }
            }
            """;
    private static final String EMPTY_CPP="""
            #include <bits/stdc++.h>
            using namespace std;

            int main() {
                ios::sync_with_stdio(false);
                cin.tie(nullptr);
                // 按左侧输入格式读入数据，示例读取一行
                string line;
                getline(cin, line);
                istringstream tokens(line);
                // 在这里实现解法，并用 cout 输出结果
                return 0;
            }
            """;
    private final StudyView study;
    final JavaEditor editor=new JavaEditor();
    private final Button run,stop;
    private final TextArea results=new TextArea();
    private volatile Judge judge;
    private Future<?> task;
    private long ticket;
    Practice(StudyView study){
        this.study=study;
        style(this,"panel");
        var l=study.lesson;
        var back=btn("参考代码与动画",study::returnDemo,"flat");
        run=action("play","运行测试",this::run,"primary");
        stop=btn("终止",this::stop,"flat");stop.setDisable(true);
        setTop(style(row(8,label(study.languageName()+" · 默写","badge"),label(l.name(),"bold"),spacer(),back,run,stop),"toolstrip"));
        var v=style(new VBox(9),"reading");
        var hint=new TitledPane("需要提示时展开",para(l.invariant(),"prose"));
        hint.setExpanded(false);hint.setAnimated(false);
        var link=study.app.problem(l);link.setId("leetcode-practice");
        v.getChildren().addAll(row(6,label("练习目标","section","green"),spacer(),link),para(l.scenario(),"prose"),
                label("ACM 输入与输出","section"),para(l.format(),"prose"),hint,
                para("编写包含 "+(study.cpp?"main()":"Main 类")+" 的完整程序。每组数据使用全新进程，按示例格式比较结果。","muted","small"));
        int i=0;
        for(var ex:l.examples()){
            v.getChildren().addAll(label("用例 "+(++i),"green","bold"),
                    para("输入\n"+ex.input()+"\n输出\n"+ex.expected(),"snippet"));
        }
        var prompt=new BorderPane(scroll(v));
        prompt.setMinSize(220,120);
        editor.setCpp(study.cpp);
        editor.setCode(study.store.get("draft",study.languageKey(),study.cpp?EMPTY_CPP:EMPTY));
        var timer=debounce(350,this::save);editor.onChange(x->timer.playFromStart());
        results.setEditable(false);results.setWrapText(true);results.setMinHeight(55);
        results.setText("只运行可信的本地 "+study.languageName()+" 代码。子进程可以访问文件与网络。\nCtrl + Enter 执行示例测试。通过可记录独立完成次数。");
        var coding=new SplitPane(editor,results);coding.setOrientation(Orientation.VERTICAL);coding.setDividerPositions(.74);
        var split=new SplitPane(prompt,coding);split.setDividerPositions(.35);setCenter(split);
        theme();
    }
    void theme(){editor.setReduced(study.app.reduced);editor.setLight(study.app.light);editor.setFontSize(study.app.fontSize);}
    void save(){if(!study.closed)study.store.put("draft",study.languageKey(),editor.getCode());}
    boolean running(){return judge!=null;}
    void run(){
        if(judge!=null)return;
        save();
        String text=editor.getCode();
        var l=study.lesson;
        run.setDisable(true);stop.setDisable(false);editor.setEditable(false);
        results.setText("编译并执行 "+l.examples().size()+" 组输入…\n");
        Judge job=new Judge(study.cpp);judge=job;
        long session=++ticket;
        task=study.app.workers.submit(()->{
            boolean all=true;
            String fail="";
            try(job) {
                int n=0;
                for(var ex:l.examples()){
                    if(Thread.currentThread().isInterrupted())return;
                    var r=job.run(text,ex.input()+"\n");
                    boolean ok=r.ok()&&normalize(r.stdout()).equals(normalize(ex.expected()));
                    String line="用例 "+(++n)+(ok?"  通过":"  未通过\n"+(r.ok()?"预期 "+ex.expected()+"\n实际 "+r.stdout().strip():r.message()))+"\n";
                    Platform.runLater(()->{if(session==ticket)results.appendText(line);});
                    if(!ok) {
                        all=false;fail=line;
                        if(!r.ok())break;
                    }
                }
            }catch(Exception ex){all=false;fail=clean(ex);}
            boolean passed=all;
            String error=fail.substring(0,Math.min(500,fail.length()));
            Platform.runLater(()->{
                if(session!=ticket)return;
                idle();
                if(passed){
                    study.store.completed(l.id());study.store.increment("solvedByLanguage",study.languageKey(),1);
                    results.appendText("\n全部示例通过。已记录一次独立完成。示例无法覆盖所有可能输入，请继续检查边界。");
                }else{
                    study.store.wrong(l.id(),study.languageName()+" 默写  "+error);
                    results.appendText("\n已加入错题记录。");
                }
                study.app.sidebar.refresh();
            });
        });
    }
    private static String normalize(String s){
        return s.strip().replace("\r\n","\n").replaceAll(",\\s+",",").replaceAll("[ \\t]+"," ");
    }
    private void idle(){judge=null;run.setDisable(false);stop.setDisable(true);editor.setEditable(true);}
    void stop(){ticket++;if(task!=null)task.cancel(true);if(judge!=null)judge.close();idle();results.appendText("\n已停止。");}
}
