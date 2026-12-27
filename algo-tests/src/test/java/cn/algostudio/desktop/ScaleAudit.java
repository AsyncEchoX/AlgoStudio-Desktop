package cn.algostudio.desktop;

import cn.algostudio.library.Catalog;
import java.awt.image.BufferedImage;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.function.BooleanSupplier;
import javax.imageio.ImageIO;
import javafx.application.Platform;
import javafx.scene.SnapshotParameters;
import javafx.scene.image.*;
import javafx.scene.layout.Region;
import javafx.scene.transform.Scale;
import javafx.stage.*;

/** Test the Win32 Glass scale inside a fresh JVM. Does not show a window or change Windows settings. */
public final class ScaleAudit {
    private static AlgoStudio app;
    private static Path dir;
    private static Stage stage;
    private static double scale;
    private static final List<String> report=new ArrayList<>();
    private static final Queue<Throwable> errors=new ConcurrentLinkedQueue<>();
    private static <T>T fx(Callable<T> action)throws Exception {
        var task=new FutureTask<>(action);Platform.runLater(task);return task.get(25,TimeUnit.SECONDS);
    }
    private static void until(BooleanSupplier done)throws Exception{
        long start=System.nanoTime();
        while(!fx(done::getAsBoolean)){
            if(System.nanoTime()-start>20_000_000_000L)throw new AssertionError("Scene not ready");
            Thread.sleep(20);
        }
    }
    private static void layout(double width,double height){
        var root=(Region)stage.getScene().getRoot();
        root.setMinSize(0,0);root.setPrefSize(width,height);root.resize(width,height);root.applyCss();root.layout();root.layout();
    }
    private static void capture(String id,int w,int h)throws Exception{
        double width=Math.floor(w/scale)-16,height=Math.floor(h/scale)-85;
        fx(()->{layout(width,height);return null;});Thread.sleep(160);
        int pw=(int)Math.floor(width*scale),ph=(int)Math.floor(height*scale);
        int[] data=fx(()->{
            layout(width,height);
            var root=(Region)stage.getScene().getRoot();
            if(app.isLearning()&&!app.current().writing()){
                var s=app.current();
                if(s.pages.getSelectionModel().getSelectedIndex()==0) {
                    if(s.canvas.getWidth()<240||s.canvas.getHeight()<56||s.watch.language.getWidth()<53||s.watch.editor.getHeight()<64)
                        throw new AssertionError("Canvas or editor collapsed for "+id+" "+s.canvas.getWidth()+" x "+s.canvas.getHeight()+"; editor "+s.watch.editor.getHeight());
                    if((id.equals("binary")||id.equals("jump2"))&&s.canvas.getHeight()<150)
                        throw new AssertionError("Pointer lane does not fit for "+id);
                    if(s.player.frame().line()!=s.watch.editor.highlightedLine())
                        throw new AssertionError("Source line mismatch");
                    report.add(String.format(Locale.ROOT,"%s   target %dx%d   logical %.0fx%.0f   board %.0fx%.0f   code %.0fx%.0f",
                            id,w,h,width,height,s.canvas.getWidth(),s.canvas.getHeight(),s.watch.editor.getWidth(),s.watch.editor.getHeight()));
                }
            }else report.add(String.format(Locale.ROOT,"%s   target %dx%d   logical %.0fx%.0f",id,w,h,width,height));
            var p=new SnapshotParameters();p.setTransform(new Scale(scale,scale));
            p.setViewport(new javafx.geometry.Rectangle2D(0,0,pw,ph));
            var image=root.snapshot(p,new WritableImage(pw,ph));
            int[] pixels=new int[pw*ph];
            image.getPixelReader().getPixels(0,0,pw,ph,PixelFormat.getIntArgbInstance(),pixels,0,pw);return pixels;
        });
        if(Arrays.stream(data).distinct().limit(151).count()<150)throw new AssertionError("Empty scene");
        var image=new BufferedImage(pw,ph,BufferedImage.TYPE_INT_ARGB);
        image.setRGB(0,0,pw,ph,data,0,pw);
        ImageIO.write(image,"png",dir.resolve(id+".png").toFile());
    }
    public static void main(String[] args)throws Exception{
        dir=Files.createDirectories(Path.of(args[0]));scale=Double.parseDouble(args[1]);
        System.setProperty("algostudio.home",Files.createTempDirectory(Files.createDirectories(dir.getParent().getParent().resolve("scale-profiles")),"profile-").toString());
        var ready=new CountDownLatch(1);
        Platform.startup(()->{
            Platform.setImplicitExit(false);
            Thread.currentThread().setUncaughtExceptionHandler((t,e)->{errors.add(e);e.printStackTrace();});
            ready.countDown();
        });
        if(!ready.await(15,TimeUnit.SECONDS))throw new AssertionError("JavaFX startup failed");
        try{
            var seen=fx(()->Screen.getPrimary().getOutputScaleX());
            report.add("Requested Windows Glass scale = "+scale+"   JavaFX Screen output scale = "+seen);
            System.out.println(report.getFirst());
            if(Math.abs(seen-scale)>.01)throw new AssertionError("JavaFX scale override not active");
            app=fx(AlgoStudio::new);app.init();
            fx(()->{stage=new Stage();app.create(stage,false);app.reduced=true;app.current().applyTheme();return null;});
            until(()->app.current().ready());
            fx(()->{app.current().seek(2);return null;});
            capture("binary",1366,768);
            fx(()->{app.setTheme("米色");app.open(Catalog.get("jump2"));return null;});
            until(()->app.current().ready());
            fx(()->{
                var s=app.current();s.mode("预测模式");
                for(int i=0;i<12&&s.player.question()==null;i++)s.step();
                if(s.player.question()==null)throw new AssertionError("Missing prediction");return null;
            });
            capture("jump2",1366,768);
            fx(()->{app.current().mode("默写模式");return null;});
            capture("practice",1366,768);
            fx(()->{app.current().returnDemo();app.setTheme("白色");app.switchTo(AlgoStudio.ScreenMode.LAB);return null;});
            capture("lab",1366,768);
            fx(()->{app.switchTo(AlgoStudio.ScreenMode.PLAN);return null;});
            capture("plan",1366,768);
            fx(()->{app.setTheme("黑色");app.switchTo(AlgoStudio.ScreenMode.COMPARE);app.comparison.showSources(true);return null;});
            until(()->app.comparison.ready());
            fx(()->{app.comparison.seek(9);return null;});
            capture("compare",1366,768);
            fx(()->{app.switchTo(AlgoStudio.ScreenMode.LEARN);app.open(Catalog.get("combine"));return null;});
            until(()->app.current().ready());
            fx(()->{app.current().seek(12);app.current().watch.inspector.getSelectionModel().select(1);return null;});
            capture("combine",1920,1080);
            fx(()->{app.setTheme("白色");app.open(Catalog.get("dijkstra"));return null;});
            until(()->app.current().ready());fx(()->{app.current().seek(14);return null;});
            capture("dijkstra",2560,1440);
            if(!errors.isEmpty())throw new AssertionError(errors);
            report.add("PASS   8 scenes   reserved 16 x 85 logical pixels for window decoration and taskbar");
            Files.write(dir.resolve("scale.txt"),report);
        }finally{
            try{if(app!=null)fx(()->{app.stop();return null;});}finally{Platform.exit();}
        }
    }
}
