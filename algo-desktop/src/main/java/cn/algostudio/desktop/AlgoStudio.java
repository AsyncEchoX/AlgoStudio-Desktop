package cn.algostudio.desktop;

import cn.algostudio.core.*;
import cn.algostudio.debugger.LabPane;
import cn.algostudio.engine.Player;
import cn.algostudio.library.Catalog;
import cn.algostudio.library.CppCatalog;
import cn.algostudio.storage.*;
import javafx.animation.*;
import javafx.application.*;
import javafx.geometry.*;
import javafx.scene.*;
import javafx.scene.control.*;
import javafx.scene.image.Image;
import javafx.scene.input.*;
import javafx.scene.layout.*;
import javafx.scene.text.Font;
import javafx.stage.*;
import javafx.util.Duration;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.time.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.stream.Collectors;
import static cn.algostudio.desktop.Fx.*;

public final class AlgoStudio extends Application {
    enum ScreenMode { LEARN, LAB, COMPARE, PLAN }
    private final LinkedHashMap<String,Tab> tabs=new LinkedHashMap<>();
    private final EnumMap<ScreenMode,Button> choices=new EnumMap<>(ScreenMode.class);
    private TabPane documents;
    private final BorderPane root=style(new BorderPane(),"studio");
    private final Label status=label("","muted"),count=label("","muted"),foot=label("本地保存","green");
    private final PauseTransition messageEnd=debounce(4700,()->status.setText(""));
    private final Timeline saveClock=new Timeline();
    private final AnimationTimer pulse=new AnimationTimer() {
        @Override public void handle(long now){
            switch(screen){
                case LEARN -> {if(current()!=null)current().pulse(now);}
                case COMPARE -> comparison.pulse(now);
                default -> {}
            }
        }
    };
    final ExecutorService workers=Executors.newVirtualThreadPerTaskExecutor();
    Stage window;
    Sidebar sidebar;
    Store store;
    boolean light,beige,reduced,cpp,presenting;
    private static final List<String> THEMES=List.of("黑色","白色","米色");
    private static final List<String> LANGUAGES=List.of("Java 21","C++20");
    private final Label runtime=label("","muted");
    private boolean changing;
    int fontSize;
    private SplitPane learn;
    private double navPosition;
    private boolean navHidden,navManual,closing,initializing=true,restoring;
    private Button sidebarToggle;
    private ComboBox<String> language,theme;
    private MenuButton config;
    private CheckMenuItem motion;
    private ScreenMode screen=ScreenMode.LEARN;
    LabPane lab;
    Comparison comparison;
    Planner plan;
    private long lastTime=System.nanoTime();
    private long carryNanos;
    private boolean recovery;
    private Exception startupError;

    @Override public void init(){
        try{
            Locale.setDefault(Locale.SIMPLIFIED_CHINESE);
            Catalog.all();
            store=new Store(Store.directory().resolve("learning.db"));
            recovery=store.flag("prefs","running");
            store.put("prefs","running",true);
        }catch(Exception e){startupError=e;}
    }
    @Override public void start(Stage primary){
        if(startupError!=null){
            var d=new Alert(Alert.AlertType.ERROR,"无法打开本地学习数据。\n"+clean(startupError)+"\n请检查 "+Store.directory()+" 的读写权限。");
            d.setHeaderText("AlgoStudio 启动失败");d.showAndWait();Platform.exit();return;
        }
        boolean checking=Boolean.getBoolean("algostudio.check");
        create(primary,!checking);
        if(checking)PackageCheck.run(this);
    }
    void create(Stage primary,boolean showWindow){
        window=primary;
        try(var stream=getClass().getResourceAsStream("/fonts/JetBrainsMono-Regular.ttf")){
            if(stream!=null)Font.loadFont(stream,14);
        }catch(IOException ignored){}
        try(var stream=getClass().getResourceAsStream("/app.png")){
            if(stream!=null)window.getIcons().add(new Image(stream));
        }catch(IOException ignored){}
        setup();
        root.widthProperty().addListener((o,a,b)->fitSidebar(b.doubleValue()));
        root.heightProperty().addListener((o,a,b)->{
            boolean compact=b.doubleValue()>0&&b.doubleValue()<630;
            if(compact&&!root.getStyleClass().contains("short-window"))root.getStyleClass().add("short-window");
            else if(!compact)root.getStyleClass().remove("short-window");
        });
        window.setTitle("AlgoStudio   ·   算法实验室");
        var bounds=Screen.getPrimary().getVisualBounds();
        double roomW=Math.max(1,bounds.getWidth()-16),roomH=Math.max(1,bounds.getHeight()-38);
        double w=Math.clamp(store.real("prefs","width",Math.min(1540,bounds.getWidth()*.95)),Math.min(880,roomW),roomW);
        double h=Math.clamp(store.real("prefs","height",Math.min(940,bounds.getHeight()*.94)),Math.min(535,roomH),roomH);
        Scene scene=new Scene(root,w,h);
        scene.getStylesheets().add(getClass().getResource("/studio.css").toExternalForm());
        scene.addEventFilter(KeyEvent.KEY_PRESSED,this::keys);
        window.setScene(scene);window.setMinWidth(Math.min(850,bounds.getWidth()));window.setMinHeight(Math.min(465,bounds.getHeight()));
        window.setFullScreenExitHint("按 Esc 或 F11 退出全屏");
        window.fullScreenProperty().addListener((o,was,now)->{
            if(!now)present(false);
            else if(isLearning()&&current()!=null&&!current().writing()&&current().pages.getSelectionModel().getSelectedIndex()==0)present(true);
        });
        window.setOnCloseRequest(e->saveAll());
        window.setMaximized(store.flag("prefs","maximized"));
        window.focusedProperty().addListener((o,a,b)->{if(!b){account();saveAll();}else lastTime=System.nanoTime();});
        if(showWindow){
            window.show();
            double x=store.real("prefs","x",window.getX()), y=store.real("prefs","y",window.getY());
            if(!window.isMaximized()&&!Screen.getScreensForRectangle(x,y,300,40).isEmpty()){
                window.setX(x);window.setY(y);
            }
        }
        saveClock.getKeyFrames().add(new KeyFrame(Duration.seconds(3),e->{account();saveAll();}));
        saveClock.setCycleCount(Animation.INDEFINITE);
        saveClock.play();pulse.start();
        store.onError(s->Platform.runLater(()->{foot.setText("未能保存");toast(s);}));
        if(recovery)toast("上次窗口未正常关闭，已恢复标签、草稿和本地学习进度。");
    }
    private void setup(){
        String name=store.get("prefs","theme",store.flag("prefs","light")?"白色":"黑色");
        beige="米色".equals(name);light=beige||"白色".equals(name);
        cpp=store.flag("prefs","cpp");reduced=store.flag("prefs","reduced");
        fontSize=Math.clamp(store.number("prefs","font",14),10,30);
        documents=style(new TabPane(),"documents");
        navPosition=position("nav",.18);
        sidebar=new Sidebar(store,this::open,()->switchTo(ScreenMode.PLAN));
        learn=new SplitPane(sidebar,documents);learn.setDividerPositions(navPosition);
        SplitPane.setResizableWithParent(sidebar,false);
        documents.setTabClosingPolicy(TabPane.TabClosingPolicy.ALL_TABS);
        documents.setMinSize(0,0);
        documents.getSelectionModel().selectedItemProperty().addListener((o,old,selected)->{
            if(!initializing&&old!=null&&old.getContent() instanceof StudyView s){s.pause();s.save();}
            if(selected!=null&&selected.getContent() instanceof StudyView){
                StudyView s=matchLanguage(selected);
                sidebar.active(s.lesson.id());
                if(!initializing){
                    store.put("recent",s.lesson.id(),System.currentTimeMillis());
                    store.put("prefs","current",s.lesson.id());
                }
                updateFooter();
            }
        });
        root.setTop(header());
        HBox.setHgrow(status,Priority.ALWAYS);status.setMaxWidth(Double.MAX_VALUE);
        root.setBottom(style(row(13,foot,status,count,runtime),"footer"));
        root.setCenter(learn);
        navManual=store.flag("prefs","navManual")||store.flag("prefs","navHidden");
        if(store.flag("prefs","navHidden"))setSidebarHidden(true);
        else fitSidebar(root.getWidth());
        String selected=store.get("prefs","current","binary");
        var ids=Arrays.stream(store.get("prefs","tabs","binary").split(",")).distinct().limit(10).toList();
        for(String id:ids)if(known(id))open(Catalog.get(id));
        if(known(selected))open(Catalog.get(selected));
        if(current()==null)open(Catalog.get("binary"));
        initializing=false;
        store.put("recent",current().lesson.id(),System.currentTimeMillis());
        switchTo(ScreenMode.LEARN);applyTheme();
    }
    private boolean known(String id){return Catalog.all().stream().anyMatch(l->l.id().equals(id));}
    private Node header(){
        var logo=glyph("logo");logo.setScaleX(1.38);logo.setScaleY(1.38);
        var brand=style(row(10,logo,label("AlgoStudio","brand")),"brand-area");
        sidebarToggle=icon("layout","显示或隐藏课程栏",this::toggleSidebar);
        var learn=nav("book","算法学习",ScreenMode.LEARN);
        var laboratory=nav("code","代码实验室",ScreenMode.LAB);
        var compare=nav("compare","算法对比",ScreenMode.COMPARE);
        var planner=nav("calendar","学习计划",ScreenMode.PLAN);
        language=id(combo(LANGUAGES,languageName(),s->{if(!changing)switchLanguage(s.startsWith("C++"));}),"language");
        language.setPrefWidth(101);language.setMinWidth(82);hint(language,"课程、默写与代码实验室所用的语言");
        theme=id(combo(THEMES,themeName(),this::setTheme),"theme");
        theme.setCellFactory(list->new ThemeCell());theme.setButtonCell(new ThemeCell());
        theme.setPrefWidth(92);theme.setMinWidth(76);hint(theme,"界面颜色 · 黑色、白色、米色");
        config=menu("more","文件、设置与备份");
        motion=new CheckMenuItem("减少动态效果");motion.setSelected(reduced);
        motion.setOnAction(e->{reduced=motion.isSelected();store.put("prefs","reduced",reduced);applyTheme();});
        config.getItems().addAll(item("打开 Java 或 C++ 文件…",this::openJava),item("导出当前代码…",this::exportCurrent),
                item("保存进度    Ctrl+S",this::saveNow),new SeparatorMenuItem(),
                item("放大代码字体",()->resize(1)),item("缩小代码字体",()->resize(-1)),motion,
                item("切换全屏    F11",this::fullscreen),item("还原默认布局",this::resetLayout),
                new SeparatorMenuItem(),item("备份学习数据为 JSON…",this::backup),item("从 JSON 恢复…",this::restore),
                item("导出笔记为 Markdown…",this::exportNotes),new SeparatorMenuItem(),item("快捷键与本地数据",this::about));
        var box=style(row(5,brand,sidebarToggle,learn,laboratory,compare,planner,spacer(),language,theme,config),"topbar");
        box.widthProperty().addListener((o,a,b)->{
            boolean compact=b.doubleValue()<1080;
            show(brand,b.doubleValue()>=810);
            for(var c:choices.values()) c.setContentDisplay(compact?ContentDisplay.TEXT_ONLY:ContentDisplay.LEFT);
        });
        return box;
    }
    private Button nav(String icon,String title,ScreenMode mode){
        var b=action(icon,title,()->switchTo(mode),"nav");choices.put(mode,b);return b;
    }
    private static final class ThemeCell extends ListCell<String>{
        private final Region sample=style(new Region(),"theme-sample");
        ThemeCell(){sample.setMinSize(12,12);sample.setPrefSize(12,12);sample.setMaxSize(12,12);setGraphicTextGap(7);}
        @Override protected void updateItem(String item,boolean empty){
            super.updateItem(item,empty);
            setText(empty?null:item);setGraphic(empty||item==null?null:sample);
            if(item!=null)sample.setStyle("-fx-background-color:"+switch(item){case "黑色"->"#191f2a";case "白色"->"#ffffff";default->"#eddbb6";});
        }
    }
    private String themeName(){return beige?"米色":light?"白色":"黑色";}
    String languageName(){return LANGUAGES.get(cpp?1:0);}
    void setTheme(String name){
        if(!THEMES.contains(name))return;
        if(!name.equals(theme.getValue())){theme.setValue(name);if(name.equals(themeName()))return;}
        beige=name.equals("米色");light=beige||name.equals("白色");
        store.put("prefs","theme",name);store.put("prefs","light",light);
        applyTheme();
    }
    private void applyTheme(){
        root.getStyleClass().removeAll("light","beige");
        if(light)root.getStyleClass().add("light");
        if(beige)root.getStyleClass().add("beige");
        for(Tab tab:tabs.values())((StudyView)tab.getContent()).applyTheme();
        if(lab!=null){lab.setLight(light);lab.setReduced(reduced);lab.setFontSize(fontSize);}
        if(comparison!=null)comparison.theme();
    }
    void toggleTheme(){setTheme(light?"黑色":"白色");}
    Lesson course(String id){return cpp?CppCatalog.get(id):Catalog.get(id);}
    private StudyView matchLanguage(Tab tab){
        StudyView old=(StudyView)tab.getContent();
        if(old.cpp==cpp)return old;
        var next=course(old.lesson.id());
        var view=new StudyView(this,next,old.releaseForLanguage());
        tab.setContent(view);
        if(presenting)view.present(true);
        return view;
    }
    boolean switchLanguage(boolean next){
        if(changing||cpp==next)return true;
        changing=true;
        try {
            if((lab!=null&&lab.isRunning()||tabs.values().stream().map(t->(StudyView)t.getContent()).anyMatch(s->s.practice!=null&&s.practice.running()))
                 &&!confirm(window,"切换语言","切换后将结束当前的运行或调试，源码和输入会保留。","切换"))return false;
            saveAll();
            for(Tab tab:tabs.values()){
                var s=(StudyView)tab.getContent();
                if(s.practice!=null&&s.practice.running())s.practice.stop();
            }
            cpp=next;
            store.put("prefs","cpp",cpp);
            if(lab!=null)lab.setCpp(cpp);
            if(current()!=null)matchLanguage(documents.getSelectionModel().getSelectedItem());
            if(comparison!=null)comparison.languageChanged();
            updateFooter();
            toast("已切换到 "+languageName()+"  ·  输入和学习进度共用，源码和断点分开保存");
            return true;
        } finally {language.setValue(languageName());changing=false;}
    }
    private void resize(int delta){fontSize=Math.clamp(fontSize+delta,10,30);store.put("prefs","font",fontSize);applyTheme();toast("代码字体  "+fontSize+" px");}
    private void updateFooter(){
        int due=(int)Catalog.all().stream().filter(l->store.due(l.id())).count();
        runtime.setText(languageName()+"  ·  离线");
        count.setText((due>0?"待复习 "+due+"   ·   ":"")+"课程 "+Catalog.all().size());
    }
    double position(String key,double fallback){return Math.clamp(store.real("divider",key,fallback),.1,.90);}
    void savePosition(String key,double value){if(value>.08&&value<.92)store.put("divider",key,value);}
    double savedSpeed(){
        double d=store.real("prefs","speed",1);return Player.SPEEDS.contains(d)?d:1;
    }
    private void resetLayout(){
        navManual=false;store.put("prefs","navManual",false);store.put("prefs","navHidden",false);
        setSidebarHidden(false);learn.setDividerPositions(.18);fitSidebar(root.getWidth());
        for(Tab t:tabs.values())((StudyView)t.getContent()).resetLayout();
        store.put("divider","watch",.68);store.put("divider","code",.575);
        navPosition=.18;toast("已还原面板布局");
    }
    void toggleSidebar(){
        if(presenting)return;
        navManual=true;
        setSidebarHidden(!navHidden);store.put("prefs","navHidden",navHidden);store.put("prefs","navManual",true);
    }
    private void fitSidebar(double width){
        if(width>0&&!presenting&&!navManual){
            if(!navHidden&&width<1040)setSidebarHidden(true);
            else if(navHidden&&width>1070)setSidebarHidden(false);
        }
    }
    private void setSidebarHidden(boolean hide){
        if(navHidden==hide)return;
        if(!navHidden){if(learn.getWidth()>0)navPosition=learn.getDividerPositions()[0];learn.getItems().remove(sidebar);}
        else{learn.getItems().addFirst(sidebar);learn.setDividerPositions(navPosition);}
        navHidden=hide;
    }
    void fullscreen(){window.setFullScreen(!window.isFullScreen());}
    void present(boolean enable){
        if(enable==presenting||current()==null)return;
        presenting=enable;
        show(root.getTop(),!enable);show(root.getBottom(),!enable);
        if(enable){
            root.getStyleClass().add("presenting");
            if(!navHidden){
                if(learn.getWidth()>0)navPosition=learn.getDividerPositions()[0];
                learn.getItems().remove(sidebar);
            }
        }else{
            root.getStyleClass().remove("presenting");
            if(!navHidden&&!learn.getItems().contains(sidebar)){
                learn.getItems().addFirst(sidebar);learn.setDividerPositions(navPosition);
            }
        }
        current().present(enable);
        if(!enable)fitSidebar(root.getWidth());
    }
    private void leavePresentation(){
        if(!presenting)return;
        present(false);if(window.isFullScreen())window.setFullScreen(false);
    }
    void switchTo(ScreenMode target){
        if(target!=ScreenMode.LEARN)leavePresentation();
        if(screen!=target){
            account();
            if(current()!=null)current().pause();
            if(comparison!=null)comparison.pause();
        }
        screen=target;
        for(var c:choices.entrySet()){
            c.getValue().getStyleClass().remove("active");if(c.getKey()==target)c.getValue().getStyleClass().add("active");
        }
        sidebarToggle.setDisable(target!=ScreenMode.LEARN);
        switch(target){
            case LEARN -> {root.setCenter(learn);if(!initializing)sidebar.refresh();}
            case LAB -> {
                if(lab==null){
                    lab=new LabPane();
                    for(boolean c:new boolean[]{false,true}){
                        String suffix=c?".cpp":"";
                        if(store.entries("lab").containsKey("source"+suffix))
                            lab.setDraft(c,store.get("lab","source"+suffix),store.get("lab","stdin"+suffix),savedBreaks(suffix));
                    }
                    lab.setCpp(cpp);
                    var save=debounce(500,this::saveLab);lab.editor().onChange(s->save.playFromStart());
                    lab.onInputChange(s->save.playFromStart());lab.onBreakpointChange(s->save.playFromStart());
                    applyTheme();
                }
                root.setCenter(lab);
            }
            case COMPARE -> {if(comparison==null)comparison=new Comparison(this);root.setCenter(comparison);}
            case PLAN -> {if(plan==null)plan=new Planner(this);else plan.refresh();root.setCenter(plan);}
        }
        updateFooter();
    }
    boolean isLearning(){return screen==ScreenMode.LEARN;}
    StudyView current(){Tab tab=documents.getSelectionModel().getSelectedItem();return tab==null?null:(StudyView)tab.getContent();}
    void open(Lesson l){
        if(presenting&&current()!=null&&!current().lesson.id().equals(l.id()))leavePresentation();
        if(screen!=ScreenMode.LEARN)switchTo(ScreenMode.LEARN);
        if(!initializing)account();
        if(!tabs.containsKey(l.id())){
            if(tabs.size()>=10){
                var old=tabs.values().stream().filter(t->!t.isSelected()).findFirst().orElseThrow();
                discard(old);documents.getTabs().remove(old);
            }
            var content=new StudyView(this,course(l.id()));
            var tab=new Tab(l.name(),content);tab.setUserData(l.id());
            tab.setOnClosed(e->discard(tab));
            tab.setOnCloseRequest(e->{if(tabs.size()==1)e.consume();});
            tabs.put(l.id(),tab);documents.getTabs().add(tab);
            tabs.values().forEach(t->t.setClosable(tabs.size()>1));
        }
        documents.getSelectionModel().select(tabs.get(l.id()));
        sidebar.active(l.id());
    }
    void openWithInput(String id,String input){
        open(Catalog.get(id));current().returnDemo();current().runInput(input);
    }
    private void discard(Tab tab){
        StudyView s=(StudyView)tab.getContent();
        tabs.remove(s.lesson.id());s.close();
        tabs.values().forEach(t->t.setClosable(tabs.size()>1));
    }
    Button problem(Lesson lesson){
        var p=cn.algostudio.library.Problem.of(lesson);
        var btn=id(action("link",p.label(),()->link(p.url()),"flat","small","problem"),"leetcode");
        btn.setAccessibleText(p.label()+"，用系统浏览器打开");
        hint(btn,(p.related()?"延伸练习，题意、接口或输入可能有差异":"查看力扣题目说明")+"\n"+p.url()+"\n点击在浏览器中打开，右键可复制链接");
        btn.setContextMenu(new ContextMenu(item("打开"+p.label(),()->link(p.url())),item("复制力扣链接",()->{
            var clip=new ClipboardContent();clip.putString(p.url());
            toast(Clipboard.getSystemClipboard().setContent(clip)?"已复制 "+p.url():"未能访问剪贴板");
        })));
        return btn;
    }
    void link(String url){
        if(url==null||!url.matches("https://leetcode[.]cn/problems/[a-z0-9-]+/"))return;
        try {getHostServices().showDocument(url);toast("已请求打开力扣网页，访问网页需要联网。右键题号可复制链接。");}
        catch(Exception e){toast("无法启动浏览器，请右键题号复制链接。");}
    }
    void toast(String s){status.setText(s);messageEnd.playFromStart();}
    void toLab(String source,String input){
        loadLab(source,input+"\n",Set.of(),false);
    }
    void loadLab(String source,String input,Set<Integer> stops,boolean debug){
        if(!allowLoad(source,input,cpp))return;
        switchTo(ScreenMode.LAB);lab.open(source);lab.setStdin(input);
        lab.editor().setBreakpoints(stops);
        if(debug)lab.debug();
    }
    private boolean allowLoad(String source,String input,boolean lang){
        String suffix=lang?".cpp":"";
        String before=lab==null?store.get("lab","source"+suffix):lab.source(lang);
        String stdin=lab==null?store.get("lab","stdin"+suffix):lab.stdin(lang);
        if((lab==null||!lab.isRunning())&&(before.isBlank()&&stdin.isBlank()||before.equals(source)&&stdin.equals(input)))return true;
        return confirm(window,"替换实验室代码","将用新的 "+LANGUAGES.get(lang?1:0)+" 源码和输入替换该语言的实验室内容，并终止当前运行。需要保留时请先导出。","替换");
    }
    private Set<Integer> savedBreaks(String suffix){
        Set<Integer> points=new HashSet<>();
        for(String n:store.get("lab","breaks"+suffix).split(","))try{
            int line=Integer.parseInt(n);if(line>0)points.add(line);
        }catch(NumberFormatException ignored){}
        return points;
    }
    private void saveLab(){
        if(lab!=null&&!restoring&&!closing){
            for(boolean c:new boolean[]{false,true}){
                String suffix=c?".cpp":"";
                store.put("lab","source"+suffix,lab.source(c));store.put("lab","stdin"+suffix,lab.stdin(c));
                store.put("lab","breaks"+suffix,lab.breakpoint(c).stream().sorted().map(String::valueOf).collect(Collectors.joining(",")));
            }
        }
    }
    private void account(){
        long now=System.nanoTime(),delta=now-lastTime;lastTime=now;
        if(window==null||!window.isFocused()||window.isIconified()||screen!=ScreenMode.LEARN||current()==null||initializing)return;
        carryNanos+=Math.min(delta,5_000_000_000L);
        if(carryNanos>=1_000_000_000L){
            store.increment("time",current().lesson.id(),carryNanos/1_000_000_000L);
            carryNanos%=1_000_000_000L;
        }
    }
    void saveAll(){
        if(initializing||closing||restoring)return;
        if(current()!=null){current().save();store.put("prefs","current",current().lesson.id());}
        store.put("prefs","tabs",String.join(",",tabs.keySet()));
        if(!navHidden&&!presenting&&learn.getWidth()>0)savePosition("nav",learn.getDividerPositions()[0]);
        saveLab();
        if(window.isShowing()&&!window.isFullScreen()){
            store.put("prefs","maximized",window.isMaximized());
            if(!window.isMaximized()&&!window.isIconified()){
                store.put("prefs","width",window.getScene().getWidth());store.put("prefs","height",window.getScene().getHeight());
                store.put("prefs","x",window.getX());store.put("prefs","y",window.getY());
            }
        }
    }
    private void saveNow(){
        saveAll();workers.submit(()->{
            try{store.flush();Platform.runLater(()->toast("已保存到本地数据库"));}
            catch(Exception e){Platform.runLater(()->toast(clean(e)));}
        });
    }
    private void keys(KeyEvent e){
        if(e.isConsumed())return;
        var code=e.getCode();
        StudyView s=current();
        if(code==KeyCode.F11){fullscreen();e.consume();return;}
        if(code==KeyCode.ESCAPE&&presenting){leavePresentation();e.consume();return;}
        if(e.isControlDown()){
            switch(code){
                case F -> {leavePresentation();if(screen==ScreenMode.LAB)lab.editor().find();
                    else if(screen==ScreenMode.LEARN&&s!=null&&s.writing())s.practice.editor.find();
                    else {switchTo(ScreenMode.LEARN);if(navHidden)toggleSidebar();sidebar.focusSearch();}}
                case S -> saveNow();
                case ENTER -> {if(screen==ScreenMode.LAB)lab.run();else if(screen==ScreenMode.LEARN&&s!=null){if(s.writing())s.practice.run();else if(s.dock.active())s.dock.submit();else s.runInput(s.input);}
                        else if(screen==ScreenMode.COMPARE)comparison.reset();}
                case O -> openJava();
                case EQUALS, ADD -> resize(1);
                case MINUS, SUBTRACT -> resize(-1);
                default -> {return;}
            }
            e.consume();return;
        }
        if(screen==ScreenMode.LAB){
            switch(code){
                case F7 -> lab.stepInto();
                case F8 -> {if(e.isShiftDown())lab.stepOut();else lab.stepOver();}
                case F9 -> lab.resume();
                default -> {return;}
            }
            e.consume();return;
        }
        if(screen==ScreenMode.PLAN || (screen==ScreenMode.LEARN&&(s==null||s.writing())))return;
        if(screen==ScreenMode.COMPARE&&(code==KeyCode.F9||code==KeyCode.F8||code==KeyCode.F7)){
            if(code==KeyCode.F9)comparison.nextBreakpoint();else comparison.step();
            e.consume();return;
        }
        if(screen==ScreenMode.LEARN&&code==KeyCode.F9){s.nextBreakpoint();e.consume();return;}
        if(screen==ScreenMode.LEARN&&code==KeyCode.F8){if(e.isShiftDown())s.stepOut();else s.step();e.consume();return;}
        if(screen==ScreenMode.LEARN&&code==KeyCode.F7){s.step();e.consume();return;}
        Node focus=window.getScene().getFocusOwner();
        for(Node n=focus;n!=null;n=n.getParent())
            if(n instanceof TextInputControl text&&text.isEditable() || n instanceof ComboBoxBase<?>)return;
        Controls.Target t=screen==ScreenMode.LEARN?s:comparison;
        switch(code){
            case SPACE -> t.toggle();
            case LEFT -> t.seek(screen==ScreenMode.LEARN?s.player.index()-1:comparison.index()-1);
            case RIGHT -> t.step();
            case HOME -> t.seek(0);
            case END -> t.seek(Integer.MAX_VALUE);
            default -> {return;}
        }
        e.consume();
    }
    private FileChooser files(String title,String extension,String name){
        var fc=new FileChooser();fc.setTitle(title);fc.getExtensionFilters().add(new FileChooser.ExtensionFilter("*."+extension,"*."+extension));
        if(name!=null)fc.setInitialFileName(name);return fc;
    }
    private void openJava(){
        var chooser=new FileChooser();chooser.setTitle("打开本地源文件");
        chooser.getExtensionFilters().addAll(new FileChooser.ExtensionFilter("Java 和 C++","*.java","*.cpp","*.cxx","*.cc"),
            new FileChooser.ExtensionFilter("Java","*.java"),new FileChooser.ExtensionFilter("C++","*.cpp","*.cxx","*.cc"));
        var f=chooser.showOpenDialog(window);
        if(f==null)return;
        try{
            if(f.length()>256*1024)throw new IOException("仅支持 256 KiB 以内的源文件。");
            String text=Files.readString(f.toPath(),StandardCharsets.UTF_8);
            if(text.startsWith("\ufeff"))text=text.substring(1);
            boolean next=!f.getName().toLowerCase(Locale.ROOT).endsWith(".java");
            if(!allowLoad(text,"",next)||!switchLanguage(next))return;
            switchTo(ScreenMode.LAB);lab.open(text);lab.setStdin("");
        }catch(Exception e){toast("读取失败，请选择 UTF-8 源文件。"+clean(e));}
    }
    void exportSource(String text){
        if(cpp){write("导出 C++ 源文件","cpp",text.contains("int main(")?"main.cpp":"Solution.cpp",text);return;}
        var name=java.util.regex.Pattern.compile("public\\s+(?:final\\s+)?class\\s+([\\p{L}_$][\\p{L}\\d_$]*)").matcher(text);
        write("导出 Java 源文件","java",(name.find()?name.group(1):"Solution")+".java",text);
    }
    private void exportCurrent(){
        if(screen==ScreenMode.LAB)exportSource(lab.editor().getCode());
        else if(current()!=null)exportSource(current().writing()?current().practice.editor.getCode():current().watch.editor.getCode());
    }
    void exportNotes(){
        saveAll();
        var text=new StringBuilder("# AlgoStudio 学习笔记\n\n");
        for(Lesson l:Catalog.all()){
            String note=store.get("notes",l.id());
            if(note.isBlank())continue;
            text.append("## ").append(l.name()).append("\n\n").append(note).append("\n\n");
        }
        write("导出算法笔记","md","AlgoStudio-笔记.md",text.toString());
    }
    private void write(String title,String ext,String name,String contents){
        var f=files(title,ext,name).showSaveDialog(window);if(f==null)return;
        workers.submit(()->{
            try{
                if(contents==null)store.backup(f.toPath());
                else store.export(f.toPath(),contents);
                Platform.runLater(()->toast("已保存 "+f.getName()));}
            catch(Exception e){Platform.runLater(()->toast(clean(e)));}
        });
    }
    private void backup(){
        saveAll();write("备份学习数据","json","AlgoStudio-"+LocalDate.now()+".json",null);
    }
    private void restore(){
        var f=files("选择 AlgoStudio 备份","json",null).showOpenDialog(window);
        if(f==null||!confirm(window,"从备份恢复","恢复会替换所有学习数据、设置和草稿。当前数据将先另存一份，恢复成功后会重新载入工作区。","恢复"))return;
        saveAll();restoring=true;root.setDisable(true);
        if(current()!=null)current().pause();
        workers.submit(()->{
            try{
                store.restore(f.toPath());
                Platform.runLater(()->{
                    initializing=true;
                    if(lab!=null)lab.close();if(comparison!=null)comparison.close();
                    for(Tab tab:tabs.values())((StudyView)tab.getContent()).abandon();
                    tabs.clear();documents.getTabs().clear();lab=null;comparison=null;plan=null;navHidden=false;
                    screen=ScreenMode.LEARN;restoring=false;store.put("prefs","running",true);
                    setup();root.setDisable(false);toast("已恢复学习数据，旧数据安全副本在本地数据目录。");
                });
            }catch(Exception e){Platform.runLater(()->{restoring=false;root.setDisable(false);toast("恢复失败。"+clean(e));});}
        });
    }
    private void about(){
        var d=new Dialog<Void>();dialog(d,window,"快捷键与本地数据");
        d.setHeaderText("AlgoStudio  ·  算法实验室");
        var body=new VBox(11,para("Space 播放或暂停    ← / → 单步    Home / End 首尾\nCtrl+滚轮 缩放画布    F11 全屏    Ctrl+F 搜索\nCtrl+S 保存    Ctrl+O 打开源码    Ctrl+Enter 执行\nF7 进入函数    F8 单步    Shift+F8 跳出    F9 继续","prose"),
                para("单击行号切换断点，F9 跳到下个断点。双击代码正文定位该行下一次执行。拖动画布平移，双击空白处复位。预测模式在关键操作前提问。拖动时间轴可以直接查看历史。","muted"),
                para("内置演示使用语义事件，C++ 会核验本机运行结果。代码实验室通过 JDI 或 GDB 逐行调试。子进程可以访问本机文件和网络，请只运行可信代码。","gold"),
                para("数据库位置\n"+store.path(),"small"));
        body.setPrefWidth(475);d.getDialogPane().setContent(body);
        d.getDialogPane().getButtonTypes().add(new ButtonType("知道了",ButtonBar.ButtonData.CANCEL_CLOSE));d.showAndWait();
    }
    @Override public void stop()throws Exception{
        if(store==null||closing)return;
        saveClock.stop();pulse.stop();account();saveAll();closing=true;
        for(Tab t:tabs.values())((StudyView)t.getContent()).close();
        if(lab!=null)lab.close();if(comparison!=null)comparison.close();
        workers.shutdownNow();store.put("prefs","running",false);store.close();
    }
}
