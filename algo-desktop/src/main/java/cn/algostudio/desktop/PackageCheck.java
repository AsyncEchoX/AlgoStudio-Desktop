package cn.algostudio.desktop;

import cn.algostudio.library.Catalog;
import cn.algostudio.library.CppCatalog;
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
    private static void require(boolean ok,String info){
        if(!ok)throw new IllegalStateException(info);
    }
    private static void log(String data)throws Exception{
        Files.writeString(Store.directory().resolve("check.log"),data+"\n",StandardOpenOption.CREATE,StandardOpenOption.APPEND);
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
                int samples=0;
                for(var l:Catalog.all())for(var e:l.examples()){
                    require(l.algorithm().run(e.input()).result().equals(e.expected()),"用例失败 "+l.id());samples++;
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
                fx(()->{app.switchTo(AlgoStudio.ScreenMode.LEARN);app.switchLanguage(true);app.setTheme("米色");return null;});
                for(String id:Catalog.STARS){
                    var l=CppCatalog.get(id);
                    fx(()->{app.open(Catalog.get(id));return null;});
                    waitFor(()->!app.current().loading,id+" C++");
                    fx(()->{
                        var s=app.current();
                        require(s.ready()&&s.cpp&&s.watch.editor.isCpp(),"C++ 课程载入失败 "+id);
                        s.seek(s.player.trace().size()/2);
                        require(s.player.frame().line()==s.watch.editor.highlightedLine(),"C++ 行号不同步 "+id);
                        require(s.player.trace().result().equals(l.examples().getFirst().expected()),"C++ 输出错误 "+id);
                        return null;
                    });
                    if(Set.of("binary","combine","reverse").contains(id))capture(app,"cpp-"+id);
                }
                int cases=0;
                for(var l:Catalog.all()){
                    var p=Problem.of(l);
                    require(p.number()>0&&p.url().startsWith("https://leetcode.cn/problems/"),"未绑定有效的相关练习");
                    var cpp=CppCatalog.get(l.id());
                    for(var ex:l.examples()){
                        require(cpp.algorithm().run(ex.input()).result().equals(ex.expected()),"C++ 样例失败 "+l.id());cases++;
                    }
                }
                log("C++20 native runner "+cases+" examples, 12 benchmark scenes and "+Catalog.all().size()+" problem links OK");
                try(Judge j=new Judge(true)){
                    var r=j.run(CppCatalog.get("binary").acm(),"1 2 2 2 4 6 8\n2\n");
                    require(r.ok()&&r.stdout().strip().equals("1"),"GCC 输出错误 "+r.message());
                    log("GCC + child C++20 program OK");
                }
                fx(()->{
                    app.setTheme("白色");
                    app.switchTo(AlgoStudio.ScreenMode.LAB);
                    var source=app.lab.editor().getCode().lines().toList();
                    int mid=java.util.stream.IntStream.range(0,source.size()).filter(i->source.get(i).contains("int mid =")).findFirst().orElseThrow()+1;
                    app.lab.editor().setBreakpoints(Set.of(mid));
                    app.lab.debug();return null;
                });
                waitFor(()->app.lab.isPaused()||!app.lab.isRunning(),"GDB 断点");
                require(fx(()->app.lab.isPaused()),"GDB 未命中断点 "+fx(()->app.lab.output()));
                fx(()->{app.lab.editor().setBreakpoints(Set.of());app.lab.stepOver();return null;});
                waitFor(()->app.lab.historySize()>=2&&app.lab.isPaused(),"GDB 单步");
                Thread.sleep(230);capture(app,"cpp-debugger");
                fx(()->{
                    int live=app.lab.editor().highlightedLine();
                    app.lab.showPrevious();require(app.lab.viewingHistory(),"历史状态未更新");
                    app.lab.showLatest();require(live==app.lab.editor().highlightedLine(),"未返回调试现场");
                    app.lab.resume();return null;
                });
                waitFor(()->!app.lab.isRunning(),"GDB 退出");
                require(fx(()->app.lab.output().contains("1")),"GDB 输出错误");
                log("GDB/MI break, step, history and resume OK");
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
