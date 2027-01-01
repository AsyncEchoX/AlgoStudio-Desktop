package cn.algostudio.desktop;
import cn.algostudio.storage.Store;
import cn.algostudio.library.Catalog;
import javafx.application.Platform;
import javafx.stage.Stage;
import java.util.*;
import java.util.concurrent.*;
import java.nio.file.*;

/** Optional compatibility check. Compiled separately by each shipped JDK in an empty test directory. */
public final class ProfileRoundTrip {
    static final String NOTES="复习递归的进入与返回，标记左子树先访问。";
    static final String JAVA="class Solution { int solve() { return 123; } }";
    static final String CPP="struct Solution { int solve() { return 456; } };";
    static final String PYTHON="def solve():\n    return 789\n";
    static final List<String> TABS=List.of("binary","unique","rob","preorder");
    // These lessons move from standalone entries into six ranked problems in 1.3.
    // In particular, two methods now share rank 1151 but must keep independent drafts.
    static final List<String> PROMOTED=List.of("cookies","climb-cost","next-greater",
            "union-find","fixed-window","fenwick","segment-tree");
    static final List<String> SUFFIXES=List.of("",".cpp",".py");
    static String migratedInput(String id){
        int index=id.equals("segment-tree")?1:0;
        return Catalog.get(id).examples().get(index).input();
    }
    static String draft(String id,String suffix){
        return "练习草稿 · "+id+suffix+"\n保留旧版输入与换行";
    }
    static final Queue<Throwable> errors=new ConcurrentLinkedQueue<>();
    static Path root;
    static String previous;
    static int originalCount;
    static void check(boolean ok,String msg){if(!ok)throw new AssertionError(msg);}
    static <T>T fx(Callable<T> task)throws Exception{
        var f=new FutureTask<>(task);Platform.runLater(f);return f.get(35,TimeUnit.SECONDS);
    }
    static void seed()throws Exception{
        check(Catalog.all().size()==originalCount,"old catalog");
        check(Files.notExists(root.resolve("learning.db")),"empty test directory required");
        try(var db=new Store(root.resolve("learning.db"))){
            db.put("prefs","theme","米色");
            db.put("prefs","speed",2.0);
            db.put("prefs","cpp",true);
            db.put("prefs","current","preorder");
            db.put("prefs","tabs",String.join(",",TABS));
            db.put("lab","source",JAVA);
            db.put("lab","source.cpp",CPP);
            db.put("lab","stdin","12 34");
            db.put("lab","stdin.cpp","56 78");
            db.put("lab","breaks","1");
            db.put("lab","breaks.cpp","1");
            if(previous.equals("1.2.0")){
                db.put("prefs","language","CPP");
                db.put("lab","source.py",PYTHON);
                db.put("lab","stdin.py","90 12");
                db.put("lab","breaks.py","2");
                db.put("breaks","preorder.py","4");
            }
            int i=0;var keys=new ArrayList<String>();
            for(var l:Catalog.all()){
                String id=l.id();keys.add(id);
                db.put("notes",id,NOTES+id);
                db.put("mastery",id,i%5);
                db.put("fav",id,i%3==1||id.equals("preorder"));
                db.put("quiz",id,2*i);
                db.put("input",id,l.examples().getFirst().input());
                i++;
            }
            if(previous.equals("1.2.0")){
                for(String id:PROMOTED){
                    db.put("input",id,migratedInput(id));
                    for(String suffix:SUFFIXES)db.put("draft",id+suffix,draft(id,suffix));
                }
            }
            db.put("input","unique","abca123xy");
            for(String id:TABS)db.put("step",id,2);
            db.put("breaks","preorder","3");
            db.put("breaks","preorder.cpp","5");
            db.reviewed("preorder",7);
            Files.writeString(root.resolve("due.txt"),db.get("review","preorder"));
            db.flush();db.backup(root.resolve("legacy-test.json"));
            Files.write(root.resolve("ids.txt"),keys);
            System.out.println("Synthetic profile created by "+previous+" with "+originalCount+" legacy lessons, 4 tabs and lab drafts.");
        }
    }
    static void verifyStore(Path file)throws Exception{
        var ids=Files.readAllLines(root.resolve("ids.txt"));
        check(ids.size()==originalCount,"key count");
        try(var db=new Store(file)){
            check(!db.flag("prefs","running"),"clean shutdown");
            check(db.get("prefs","theme").equals("米色")&&db.real("prefs","speed",1)==2,"theme/speed");
            check(db.get("prefs","current").equals("preorder"),"active tab");
            check(db.flag("prefs","cpp"),"language");
            check(new HashSet<>(Arrays.asList(db.get("prefs","tabs").split(","))).equals(new HashSet<>(TABS)),"tabs");
            for(int i=0;i<ids.size();i++){
                String id=ids.get(i);
                check(Catalog.get(id).id().equals(id),"preserve legacy lesson "+id);
                check(db.get("notes",id).equals(NOTES+id),"notes "+id);
                check(db.mastery(id)==i%5,"mastery "+id);
                check(db.flag("fav",id)==(i%3==1||id.equals("preorder")),"favorites "+id);
                check(db.number("quiz",id,-1)==2*i,"quiz "+id);
            }
            if(previous.equals("1.2.0")){
                for(String id:PROMOTED){
                    check(db.get("input",id).equals(migratedInput(id)),"migrated input "+id);
                    for(String suffix:SUFFIXES){
                        check(db.get("draft",id+suffix).equals(draft(id,suffix)),"practice draft "+id+suffix);
                    }
                }
                check(db.get("prefs","language").equals("CPP")," language name");
                check(db.get("lab","source.py").equals(PYTHON)&&db.get("lab","stdin.py").equals("90 12"),"Python draft");
                check(db.get("lab","breaks.py").equals("2")&&db.get("breaks","preorder.py").equals("4"),"Python breaks");
            }
            check(db.get("lab","source").equals(JAVA)&&db.get("lab","source.cpp").equals(CPP),"drafts");
            check(db.get("lab","stdin").equals("12 34")&&db.get("lab","stdin.cpp").equals("56 78"),"draft input");
            check(db.get("breaks","preorder").equals("3")&&db.get("breaks","preorder.cpp").equals("5"),"breakpoints");
            check(db.get("input","unique").equals("abca123xy"),"input");
            check(!db.get("review","preorder").isBlank()&&db.get("review","preorder").equals(
                    Files.readString(root.resolve("due.txt"))),"review date");
            check(db.number("step","preorder",-1)==2,"saved index");
            db.flush();
        }
    }
    static void ready(AlgoStudio app,String id)throws Exception{
        long until=System.nanoTime()+TimeUnit.SECONDS.toNanos(30);
        while(!fx(()->app.current()!=null&&app.current().lesson.id().equals(id)&&app.current().ready()&&!app.current().loading)){
            check(System.nanoTime()<until,"timed out "+id+" "+errors);
            Thread.sleep(35);
        }
    }
    static void inspect(boolean legacy)throws Exception{
        var latch=new CountDownLatch(1);
        Platform.startup(()->{
            Platform.setImplicitExit(false);
            Thread.currentThread().setUncaughtExceptionHandler((th,err)->errors.add(err));
            latch.countDown();
        });
        check(latch.await(20,TimeUnit.SECONDS),"startup");
        var app=fx(AlgoStudio::new);
        try{
            app.init();
            check(app.store.path().equals(root.resolve("learning.db")),"isolated database");
            int expected=originalCount;
            if(!legacy){
                var catalog=new java.util.Properties();
                try(var input=Catalog.class.getResourceAsStream("/catalog.properties")) { catalog.load(input); }
                expected=Integer.parseInt(catalog.getProperty("lessons"));
            }
            check(Catalog.all().size()==expected,"expected course count");
            fx(()->{app.create(new Stage(),false);return null;});
            ready(app,"preorder");
            for(String id:List.of("preorder","unique","rob","binary","preorder")){
                fx(()->{app.open(Catalog.get(id));return null;});
                ready(app,id);
                fx(()->{
                    var current=app.current();
                    check(app.beige&&current.cpp,"theme/language "+id);
                    check(current.player.speed()==2.0,"speed "+id);
                    check(current.player.index()==2,"restore step "+id+" "+current.player.index());
                    check(current.watch.editor.highlightedLine()==current.player.frame().line(),"restore highlight "+id);
                    if(id.equals("unique"))check(current.input.equals("abca123xy"),"restored input");
                    if(id.equals("preorder"))check(current.watch.editor.breakpoints().equals(Set.of(5)),"C++ breaks");
                    return null;
                });
            }
        }finally{
            try{fx(()->{app.stop();return null;});}finally{Platform.exit();}
        }
        check(errors.isEmpty(),"FX errors "+errors);
    }
    public static void main(String[] args)throws Exception{
        root=Path.of(args[0]).toAbsolutePath().normalize();
        check(root.getFileName().toString().matches("mock-profile-[0-9a-f]{32}"),"use synthetic test folder");
        check(root.getParent().getFileName().toString().matches("upgrade-[0-9a-f]{32}"),"profile path");
        check(root.getParent().getParent().getFileName().toString().equals("build"),"test output path");
        check(Files.isDirectory(root)&&!Files.isSymbolicLink(root),"expected test directory");
        check(args[1].equals("seed")||args[1].equals("verify"),"unknown mode");
        System.setProperty("algostudio.home",root.toString());
        check(Store.directory().equals(root),"private test folder");
        previous=args[2];
        check(Set.of("1.0.1","1.1.0","1.2.0").contains(previous),"unknown previous image");
        originalCount=previous.equals("1.0.1")?168:368;
        boolean old=args[1].equals("seed");
        if(old)seed();
        Path live=root.resolve("learning.db");
        verifyStore(live);
        inspect(old);
        verifyStore(live);
        if(!old){
            Path restored=root.resolve("import-test.db");
            check(Files.notExists(restored),"refusing to restore into an existing database");
            try(var copy=new Store(restored)){
                copy.restore(root.resolve("legacy-test.json"));
            }
            verifyStore(restored);
        }
        System.out.println("PASS "+(old?previous:"1.3.1")+" restored "+originalCount+" lesson IDs, notes, mastery, favorites, quiz, review, four tabs, step, active code, language, speed, theme, breakpoints and drafts for "+(previous.equals("1.2.0")?"three":"two")+" languages"+
                (previous.equals("1.2.0")?", seven migrated inputs and 21 practice drafts":"")+(old?"":". Restored legacy JSON to a new test database"));
    }
}
