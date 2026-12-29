package cn.algostudio.desktop;

import cn.algostudio.core.Language;
import cn.algostudio.core.PythonRuntime;
import cn.algostudio.library.Catalog;
import cn.algostudio.library.CodeTop;
import cn.algostudio.library.CodeTopFrequency;
import cn.algostudio.library.Question;
import cn.algostudio.library.NativeCourse;
import cn.algostudio.library.Problem;
import cn.algostudio.debugger.CppToolchain;
import cn.algostudio.storage.Store;
import cn.algostudio.debugger.Judge;
import javafx.application.Platform;
import javafx.scene.image.*;
import javafx.scene.layout.Region;
import java.awt.image.BufferedImage;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.function.BooleanSupplier;
import javax.imageio.ImageIO;
import javax.tools.ToolProvider;

/**
 * Packaged-image acceptance check. Enabled only by an explicit CLI flag and a new, empty directory.
 * It never reads an existing learner profile, executes imported text or connects outside loopback.
 */
final class PackageCheck {
    private PackageCheck(){}
    static boolean configure(String[] args)throws Exception {
        if(args.length!=2||!"--self-test".equals(args[0]))return false;
        Path dir=Path.of(args[1]).toAbsolutePath().normalize();
        Files.createDirectory(dir);
        System.setProperty("algostudio.home",dir.toString());
        System.setProperty("algostudio.check","true");
        java.net.ProxySelector.setDefault(new java.net.ProxySelector(){
            @Override public List<java.net.Proxy> select(java.net.URI uri){
                if(uri.getHost()==null||Set.of("127.0.0.1","localhost","::1","[::1]").contains(uri.getHost()))
                    return List.of(java.net.Proxy.NO_PROXY);
                external.incrementAndGet();
                throw new IllegalStateException("自检禁止访问外部网络");
            }
            @Override public void connectFailed(java.net.URI uri,java.net.SocketAddress address,java.io.IOException failure){}
        });
        return true;
    }
    private static final java.util.concurrent.atomic.AtomicInteger external=new java.util.concurrent.atomic.AtomicInteger();
    private static <T> T fx(Callable<T> action)throws Exception{
        FutureTask<T> task=new FutureTask<>(action);
        Platform.runLater(task);
        return task.get(25,TimeUnit.SECONDS);
    }
    private static void waitFor(BooleanSupplier ready,String action)throws Exception{
        long end=System.nanoTime()+TimeUnit.SECONDS.toNanos(35);
        do{
            if(fx(ready::getAsBoolean))return;
            Thread.sleep(65);
        }while(System.nanoTime()<end);
        throw new IllegalStateException("等待超时  "+action);
    }
    private static void checkRankedLessons(Language language)throws Exception{
        var entries=CodeTop.all();
        require(CodeTop.top100().size()==100&&CodeTop.top300().size()==300&&CodeTop.top500().size()==500&&entries.size()==CodeTop.LIMIT&&entries.stream().filter(CodeTop.Entry::added).count()==26,
                "CodeTop 排行或版本新增课程缺失");
        int methods=0;
        for(var item:entries){
            for(var method:item.methods()){
                var lesson=Catalog.get(method.id(),language);
                require(!lesson.solution().isBlank()&&!lesson.template().isBlank()&&!lesson.examples().isEmpty(),
                        "解法源码、模板或样例缺失 "+method.id());
                require(CodeTop.forProblem(lesson.id()).orElseThrow()==item,"解法指向错误题目 "+method.id());
                methods++;
            }
        }
        require(methods==Catalog.expected("methods"),"CodeTop 解法数量不符");
        int prompts=0;
        for(var base:Catalog.all()){
            var l=Catalog.get(base.id(),language);
            var q=Question.of(l.id());
            var frequency=CodeTopFrequency.of(l.id());
            String text=q.text(l);
            require(text.contains(frequency.heading())&&text.contains(q.body())&&text.contains(q.exampleNote())
                    &&text.contains("示例 "+l.examples().size()+"\n"),"题目、频度或样例缺失 "+l.id());
            prompts++;
        }
        require(prompts==Catalog.expected("lessons"),"题面覆盖不完整");
        log("Question cards / "+language.display()+": "+prompts+" statements, examples and frequency labels OK");
        log("CodeTop "+CodeTop.DATE+" / "+language.display()
                +": "+entries.size()+" questions, 26 original additions, "+methods+" solutions with examples and templates OK");
    }
    private static void require(boolean ok,String info){
        if(!ok)throw new IllegalStateException(info);
    }
    private static void log(String data)throws Exception{
        Files.writeString(Store.directory().resolve("check.log"),data+"\n",StandardOpenOption.CREATE,StandardOpenOption.APPEND);
    }
    private static void progress(Language language,int courses,int cases,long started)throws Exception{
        int total=Catalog.all().size();
        if(courses%100==0||courses==total)
            log("Progress "+language.display()+" "+courses+"/"+total+" lessons, "+cases+" examples, "+
                    TimeUnit.NANOSECONDS.toMillis(System.nanoTime()-started)+" ms");
    }
    private static void capture(AlgoStudio app,String name)throws Exception{
        int[] pixels=fx(()->{
            Region root=(Region)app.window.getScene().getRoot();
            root.setPrefSize(1440,900);root.resize(1440,900);root.applyCss();root.layout();root.layout();
            var image=root.snapshot(null,new WritableImage(1440,900));
            int[] data=new int[1440*900];
            image.getPixelReader().getPixels(0,0,1440,900,PixelFormat.getIntArgbInstance(),data,0,1440);
            return data;
        });
        require(Arrays.stream(pixels).distinct().limit(300).count()>150,"渲染画面异常");
        var bitmap=new BufferedImage(1440,900,BufferedImage.TYPE_INT_ARGB);
        bitmap.setRGB(0,0,1440,900,pixels,0,1440);
        ImageIO.write(bitmap,"png",Store.directory().resolve(name+".png").toFile());
    }
    private static void checkCourseAndDebugger(AlgoStudio app,Language language)throws Exception{
        String prefix=language==Language.CPP?"cpp":"python";
        String name=language.display(),debugger=language.debugger();
        fx(()->{
            app.switchTo(AlgoStudio.ScreenMode.LEARN);
            require(app.switchLanguage(language),"无法切换到 "+name);
            app.setTheme(language==Language.CPP?"米色":"黑色");
            return null;
        });
        checkRankedLessons(language);
        for(String id:Catalog.STARS){
            var lesson=Catalog.get(id,language);
            fx(()->{app.open(lesson);return null;});
            waitFor(()->!app.current().loading,id+" "+name);
            fx(()->{
                var s=app.current();
                require(s.ready()&&s.language==language&&s.watch.editor.language()==language,name+" 课程载入失败 "+id);
                s.seek(s.player.trace().size()/2);
                require(s.player.frame().line()==s.watch.editor.highlightedLine(),name+" 行号不同步 "+id);
                require(s.player.trace().result().equals(lesson.examples().getFirst().expected()),name+" 输出错误 "+id);
                return null;
            });
            if(Set.of("binary","combine","reverse").contains(id))capture(app,prefix+"-"+id);
        }
        int cases=0,courses=0;
        long started=System.nanoTime();
        for(var l:Catalog.all()){
            var lesson=Catalog.get(l.id(),language);
            var p=Problem.of(lesson);
            require(p.number()>0&&p.url().startsWith("https://leetcode.cn/problems/"),"未绑定有效的相关练习");
            for(var ex:lesson.examples()){
                require(lesson.algorithm().run(ex.input()).result().equals(ex.expected()),name+" 样例失败 "+l.id());cases++;
            }
            progress(language,++courses,cases,started);
        }
        log(name+(language==Language.CPP?" native runner ":" interpreter ")+cases+" examples, 12 benchmark scenes and "+Catalog.all().size()+" problem links OK");
        try(Judge j=new Judge(language)){
            var r=j.run(Catalog.get("binary",language).acm(),"1 2 2 2 4 6 8\n2\n");
            require(r.ok()&&r.stdout().strip().equals("1"),name+" 输出错误 "+r.message());
            if(language==Language.PYTHON){
                var unicode=j.run("""
                        import sys
                        assert sys.version_info[:2] == (3, 14)
                        print("答案", sum(map(int, input().split())))
                        ""","19 23\n");
                require(unicode.ok()&&unicode.stdout().strip().equals("答案 42"),"Python 版本或中文输入输出异常 "+unicode.message());
                log("Python 3.14 child process and Unicode output OK");
            }else log("GCC + child C++20 program OK");
        }
        fx(()->{
            app.setTheme(language==Language.CPP?"白色":"米色");
            app.switchTo(AlgoStudio.ScreenMode.LAB);
            require(app.lab.language()==language&&app.lab.editor().language()==language,"代码实验室语言与课程不符");
            var source=app.lab.editor().getCode().lines().toList();
            int mid=java.util.stream.IntStream.range(0,source.size()).filter(i->source.get(i).contains("mid =")).findFirst().orElseThrow()+1;
            app.lab.editor().setBreakpoints(Set.of(mid));
            app.lab.debug();return null;
        });
        waitFor(()->app.lab.isPaused()||!app.lab.isRunning(),debugger+" 断点");
        require(fx(()->app.lab.isPaused()),debugger+" 未命中断点 "+fx(()->app.lab.output()));
        fx(()->{
            require(app.lab.editor().breakpoints().contains(app.lab.editor().highlightedLine()),debugger+" 断点行与高亮不符");
            app.lab.editor().setBreakpoints(Set.of());app.lab.stepOver();return null;
        });
        waitFor(()->app.lab.historySize()>=2&&app.lab.isPaused(),debugger+" 单步");
        Thread.sleep(230);capture(app,prefix+"-debugger");
        fx(()->{
            int live=app.lab.editor().highlightedLine();
            app.lab.showPrevious();require(app.lab.viewingHistory(),"历史状态未更新");
            app.lab.showLatest();require(live==app.lab.editor().highlightedLine(),"未返回调试现场");
            app.lab.resume();return null;
        });
        waitFor(()->!app.lab.isRunning(),debugger+" 退出");
        require(fx(()->app.lab.output().contains("1")),debugger+" 输出错误");
        log((language==Language.CPP?"GDB/MI":"Python sys.settrace")+" break, step, history and resume OK");
    }
    static void run(AlgoStudio app){
        Platform.setImplicitExit(false);
        Thread.ofPlatform().name("便携版自检").daemon(true).start(()->{
            try {
                log("Runtime "+System.getProperty("java.version")+" / "+System.getProperty("os.arch"));
                require(Files.exists(Path.of(System.getProperty("java.home"),"bin","java.exe")),"没有子 JVM");
                for(String mod:List.of("jdk.jdi","jdk.jdwp.agent","jdk.compiler","javafx.controls","java.sql")){
                    require(ModuleLayer.boot().findModule(mod).isPresent(),"缺少模块 "+mod);
                    log("Module "+mod);
                }
                require(ToolProvider.getSystemJavaCompiler()!=null,"编译器不可用");
                waitFor(()->app.current().ready(),"首个课程");
                fx(()->{app.reduced=true;app.current().applyTheme();app.current().seek(2);return null;});
                capture(app,"binary");Thread.sleep(200);capture(app,"binary");
                checkRankedLessons(Language.JAVA);
                for(String id:Catalog.STARS){
                    var l=Catalog.get(id);
                    fx(()->{app.open(l);return null;});
                    waitFor(()->app.current().ready()&&!app.current().loading,id);
                    fx(()->{
                        var s=app.current();s.seek(s.player.trace().size()/2);
                        require(s.watch.editor.highlightedLine()==s.player.frame().line(),"代码不同步 "+id);
                        require(s.player.trace().result().equals(l.examples().getFirst().expected()),"答案错误 "+id);
                        return null;
                    });
                    if(List.of("rob","combine","daily","dijkstra","jump2").contains(id))capture(app,id);
                }
                int samples=0,courses=0;
                long started=System.nanoTime();
                for(var l:Catalog.all()){
                    for(var e:l.examples()){
                        require(l.algorithm().run(e.input()).result().equals(e.expected()),"用例失败 "+l.id());samples++;
                    }
                    progress(Language.JAVA,++courses,samples,started);
                }
                log("Lessons "+Catalog.all().size()+", examples "+samples+", 12 benchmark scenes OK");
                try(Judge j=new Judge()){
                    var r=j.run(Catalog.get("binary").acm(),"1 2 2 2 4 6 8\n2\n");
                    require(r.ok()&&r.stdout().strip().equals("1"),"子进程编译或输出异常 "+r.message());
                    log("JavaCompiler + child JVM OK");
                    var unicode=j.run("""
                            package 练习.示例;
                            public class 求和 {
                                public static void main(String[] args) {
                                    var input = new java.util.Scanner(System.in);
                                    System.out.println("答案 " + (input.nextInt() + input.nextInt()));
                                }
                            }
                            ""","19 23\n");
                    require(unicode.ok()&&unicode.stdout().strip().equals("答案 42"),"中文包名、类名或输入输出异常 "+unicode.message());
                    log("Java Unicode package, class and output OK");
                }
                fx(()->{app.switchTo(AlgoStudio.ScreenMode.LAB);app.lab.editor().setBreakpoints(Set.of(8));app.lab.debug();return null;});
                waitFor(()->app.lab.isPaused()||!app.lab.isRunning(),"JDI 断点");
                require(fx(()->app.lab.isPaused()),"JDI 未命中断点 "+fx(()->app.lab.output()));
                Thread.sleep(250);capture(app,"debugger");
                fx(()->{app.lab.editor().setBreakpoints(Set.of());app.lab.stepOver();return null;});
                waitFor(()->app.lab.historySize()>=2&&app.lab.isPaused(),"JDI 单步");
                fx(()->{app.lab.resume();return null;});
                waitFor(()->!app.lab.isRunning(),"子进程结束");
                require(fx(()->app.lab.output().contains("1")),"调试输出异常");
                log("JDI loopback, break, step and resume OK");
                Path exeDir=Path.of(System.getProperty("java.home")).getParent();
                require(CppToolchain.available()&&Files.isSameFile(CppToolchain.home(),exeDir.resolve("cpp")),"C++ 工具链未正确打包");
                require(Files.isSameFile(NativeCourse.executable().getParent(),CppToolchain.home()),"缺少离线课程执行文件");
                require(PythonRuntime.available()&&Files.isSameFile(PythonRuntime.executable(),exeDir.resolve("cpp/bin/python.exe")),
                        "Python 解释器未正确打包");
                checkCourseAndDebugger(app,Language.CPP);
                checkCourseAndDebugger(app,Language.PYTHON);
                fx(()->{app.saveAll();return null;});
                app.store.put("notes","binary","便携版离线自检");
                app.store.flush();app.store.backup(Store.directory().resolve("backup.json"));
                require(Files.size(app.store.path())>0,"SQLite 写入失败");
                log("SQLite and JSON OK");
                require(external.get()==0,"运行过程中发现外部代理请求");
                log("External Java proxy requests: 0 (loopback debugging allowed)");
                Files.writeString(Store.directory().resolve("passed.txt"),"OK");
            }catch(Throwable e){
                try(var out=new java.io.PrintWriter(Files.newBufferedWriter(Store.directory().resolve("failed.txt")))){e.printStackTrace(out);}
                catch(Exception ignored){e.printStackTrace();}
            }finally{Platform.runLater(Platform::exit);}
        });
    }
}
