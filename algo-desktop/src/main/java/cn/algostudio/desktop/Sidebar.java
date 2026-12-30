package cn.algostudio.desktop;

import cn.algostudio.core.Lesson;
import cn.algostudio.library.Catalog;
import cn.algostudio.library.CodeTop;
import cn.algostudio.library.CodeTopFrequency;
import cn.algostudio.library.Problem;
import cn.algostudio.storage.Store;
import javafx.css.PseudoClass;
import javafx.geometry.Insets;
import javafx.scene.control.*;
import javafx.scene.input.KeyCode;
import javafx.scene.input.KeyEvent;
import javafx.scene.input.MouseButton;
import javafx.scene.input.MouseEvent;
import javafx.scene.layout.*;
import java.util.*;
import java.util.function.*;
import static cn.algostudio.desktop.Fx.*;

final class Sidebar extends BorderPane {
    static final List<String> GROUPS=List.of("结构操作","基础算法","数组与双指针","滑动窗口","链表","栈队列与堆","二叉树","递归与回溯","贪心","动态规划","图论","进阶数据结构","技巧","字符串","哈希表","数学");
    private static final String TOP="CodeTop 100", MIDDLE_TOP="CodeTop 300", TOP_500="CodeTop 500", ALL_TOP="CodeTop 全榜", BY_METHOD="按最优解分类";
    private static final String BY_COUNT="按出现次数";
    private static final List<String> MODES=List.of("算法分类",BY_METHOD,TOP,MIDDLE_TOP,TOP_500,ALL_TOP,"LeetCode 热题 100",BY_COUNT,"最近学习","我的收藏","我的笔记","到期复习","错题记录");
    private static final List<String> DIFF=List.of("全部难度","简单","中等","困难");
    private record Entry(String name,String detail,Lesson lesson,List<Entry> children,boolean open) {
        Entry(String name,String detail,Lesson lesson){this(name,detail,lesson,List.of(),false);}
        static Entry group(String name,List<Entry> children,boolean open){
            return new Entry(name,Integer.toString(children.size()),null,List.copyOf(children),open);
        }
    }
    private static final PseudoClass GROUP=PseudoClass.getPseudoClass("group");
    private static final PseudoClass CURRENT=PseudoClass.getPseudoClass("current");
    private static final PseudoClass NARROW=PseudoClass.getPseudoClass("narrow");
    private final Map<String,Button> rankButtons=new LinkedHashMap<>();
    private String rankScope="";
    final TextField search=new TextField();
    final ListView<Entry> tree=new ListView<>() {
        @Override protected void layoutChildren(){
            super.layoutChildren();
            updateFoldButton();
        }
    };
    private final Button fold=id(btn("",this::foldCurrentGroup,"fold-at-scroll"),"fold-current-group");
    private int foldIndex=-1;
    private javafx.scene.control.skin.VirtualFlow<?> observed;
    private final javafx.beans.value.ChangeListener<Number> onScroll=(observable,before,after)->updateFoldButton();
    private final Label counts=label("","dim");
    private final Set<String> expanded=new HashSet<>(List.of("精选案例"));
    private final Set<String> methodGroups=new HashSet<>(List.of("滑动窗口"));
    private final Set<String> foldedMatches=new HashSet<>();
    private final Store store;
    private final Consumer<Lesson> select;
    private final ComboBox<String> modes;
    private final ComboBox<String> difficulty,level,topic;
    private final VBox filters;
    private String current="binary";
    private boolean changing;
    Sidebar(Store store, Consumer<Lesson> select,Runnable plans) {
        this.store=store;this.select=select;
        style(this,"sidebar");setMinWidth(165);setPrefWidth(235);setMaxWidth(340);
        widthProperty().addListener((o,before,width)->pseudoClassStateChanged(NARROW,width.doubleValue()<195));
        id(tree,"course-list");
        id(counts,"course-count");
        search.setPromptText("算法、题号或 ct300");search.setMinWidth(25);id(search,"search");
        HBox.setHgrow(search,Priority.ALWAYS);
        HBox field=style(row(2,glyph("search"),search),"search-area");hint(search,"Ctrl+F · Enter 打开首个结果\n输入 ct101 或 65次 查榜单。还可搜 关联、关联 5次、未收录。");
        search.textProperty().addListener((o,a,b)->{foldedMatches.clear();refresh();});
        search.setOnAction(e->tree.getItems().stream().filter(t->t.lesson()!=null).findFirst().ifPresent(t->select.accept(t.lesson())));
        modes=combo(MODES,MODES.getFirst(),this::modeChanged);id(modes,"course-mode");modes.setMaxWidth(Double.MAX_VALUE);
        HBox.setHgrow(modes,Priority.ALWAYS);
        var view=icon("input","筛选知识点、难度和掌握程度",this::toggleFilters);
        id(view,"course-filters");
        var levels=new ArrayList<>(Store.LEVELS);levels.addFirst("全部掌握程度");
        var topics=new ArrayList<>(GROUPS);topics.addFirst("全部知识点");
        difficulty=combo(DIFF,DIFF.getFirst(),s->refresh());id(difficulty,"course-difficulty");level=combo(levels,levels.getFirst(),s->refresh());
        topic=combo(topics,topics.getFirst(),s->refresh());
        for(var c:List.of(topic,difficulty,level))c.setMaxWidth(Double.MAX_VALUE);
        filters=new VBox(5,topic,difficulty,level,btn("清空筛选",this::clearFilters,"flat","small"));
        show(filters,false);
        var up=glyph("down");
        up.setRotate(180);
        fold.setGraphic(up);fold.setGraphicTextGap(3);
        fold.setMinWidth(0);
        fold.setFocusTraversable(true);
        fold.maxWidthProperty().bind(widthProperty().subtract(140));
        show(fold,false);
        var actions=style(row(3,icon("clock","最近学习",()->mode("最近学习")),icon("star","我的收藏",()->mode("我的收藏")),
                icon("note","我的笔记",()->mode("我的笔记")),icon("calendar","复习计划",plans),spacer(),counts,fold),"course-shortcuts");
        Label heading=label("CodeTop","rank-title");
        heading.setMinWidth(Region.USE_PREF_SIZE);
        heading.visibleProperty().bind(widthProperty().greaterThanOrEqualTo(190));
        heading.managedProperty().bind(heading.visibleProperty());
        heading.textProperty().bind(javafx.beans.binding.Bindings.when(widthProperty().lessThan(225)).then("CT").otherwise("CodeTop"));
        var rankedLinks=row(3,heading,rankShortcut(TOP,"ct100"),rankShortcut(MIDDLE_TOP,"ct300"),
                rankShortcut(TOP_500,"ct500"),rankShortcut(ALL_TOP,"ct-all"));
        updateRankButtons();
        var top=style(new VBox(7,field,row(4,modes,view),rankedLinks,filters,actions),"sidebar-top");
        setTop(top);
        tree.setPlaceholder(para("没有匹配的课程\n试试其他关键词或筛选条件","muted"));
        tree.setMinHeight(50);tree.setFixedCellSize(44);
        tree.widthProperty().addListener((o,a,b)->{
            if(sizeClass(a.doubleValue())!=sizeClass(b.doubleValue()))tree.refresh();
        });
        tree.setCellFactory(l->new ListCell<>() {
            {
                // A header is a disclosure control, independent of the selected lesson.
                // Read the current item at click time as ListView recycles its cells.
                addEventFilter(MouseEvent.MOUSE_PRESSED,e->{
                    if(headerClick(e)){
                        tree.requestFocus();
                        tree.getFocusModel().focus(getIndex());
                        e.consume();
                    }
                });
                addEventFilter(MouseEvent.MOUSE_CLICKED,e->{
                    if(headerClick(e) && e.isStillSincePress()){
                        e.consume();
                        toggleGroup(getIndex());
                    }
                });
            }
            private boolean headerClick(MouseEvent event){
                return event.getButton()==MouseButton.PRIMARY && !isEmpty() && getItem()!=null && getItem().lesson()==null;
            }
            @Override protected void updateItem(Entry entry,boolean empty) {
                super.updateItem(entry,empty);
                setText(null);setGraphic(null);setTooltip(null);setAccessibleText(null);pseudoClassStateChanged(GROUP,false);
                if(empty||entry==null)return;
                Lesson lesson=entry.lesson();
                boolean group=lesson==null;
                pseudoClassStateChanged(GROUP,group);
                Label name=label(entry.name(),group?"bold":"course-name");
                name.setMaxWidth(Double.MAX_VALUE);HBox.setHgrow(name,Priority.ALWAYS);
                HBox line;
                VBox entryBox=null;
                if(group){
                    line=row(6,glyph(entry.open()?"down":"next"),name,label(entry.detail(),"dim"));
                    setAccessibleText(entry.name()+"，"+entry.detail()+" 项，"+(entry.open()?"已展开":"已收起"));
                    hint(this,entry.name()+" · "+entry.detail()+" 项，"+(entry.open()?"点击收起":"点击展开"));
                }else{
                    var dot=label(store.flag("fav",lesson.id())?"★":"●",store.flag("fav",lesson.id())?"gold":
                            switch(levelOf(lesson)){case 1->"green";case 2->"gold";default->"red";});
                    dot.setStyle("-fx-font-size:"+(store.flag("fav",lesson.id())?"12px":"8px"));
                    dot.setMinWidth(11);
                    var detail=label(entry.detail(),"dim","mono"); detail.setMinWidth(USE_PREF_SIZE);
                    var top=CodeTop.forProblem(lesson.id());
                    name.setMinWidth(0);
                    line=row(4,dot,name,detail);
                    line.setPadding(new Insets(0,0,0,2));
                    var count=CodeTopFrequency.of(lesson.id());
                    String guide=top.map(it->it.description(lesson.id())).orElseGet(count::description);
                    var badge=label(count.badge(),"ct-badge");
                    badge.setMinWidth(USE_PREF_SIZE);
                    badge.setAccessibleText(guide);
                    double width=tree.getWidth();
                    String subtitle="";
                    if(top.isPresent()){
                        var item=top.get();
                        boolean best=item.preferred(lesson.id());
                        if(!best)badge.getStyleClass().add("variant");
                        subtitle=best?item.category():item.nameOf(lesson.id());
                        if(best&&width>=233)subtitle="最优解 · "+subtitle;
                        if(width<205)subtitle=width<183?"":item.methods().size()+" 解法";
                    }else{
                        badge.getStyleClass().add(count.direct()?"outside":"reference");
                        if(width>=205)subtitle=count.direct()?lesson.topics().split(",")[0]:count.sourceTitle();
                    }
                    var method=label(subtitle,"ct-subtitle");
                    method.setMinWidth(0);method.setMaxWidth(Double.MAX_VALUE);
                    HBox.setHgrow(method,Priority.ALWAYS);
                    var info=row(5,badge,method);
                    info.setPadding(new Insets(0,0,0,17));
                    entryBox=new VBox(1,line,info);
                    entryBox.setAlignment(javafx.geometry.Pos.CENTER_LEFT);
                    setAccessibleText(entry.name()+" "+entry.detail()+" "+guide);
                    hint(this,lesson.name()+" · "+entry.detail()+" · "+DIFF.get(levelOf(lesson))+" · "+Store.LEVELS.get(store.mastery(lesson.id()))+"\n"+guide+"\n"+lesson.scenario());
                }
                Region content=entryBox==null?line:entryBox;
                content.prefWidthProperty().bind(tree.widthProperty().subtract(44));
                content.maxWidthProperty().bind(content.prefWidthProperty());
                setGraphic(content);
            }
        });
        tree.getSelectionModel().selectedItemProperty().addListener((o,a,b)->{
            if(!changing && b!=null && b.lesson()!=null)select.accept(b.lesson());
        });
        tree.addEventFilter(KeyEvent.KEY_PRESSED,e->{
            int index=tree.getFocusModel().getFocusedIndex();
            if(index<0 || index>=tree.getItems().size() || e.isAltDown() || e.isControlDown() || e.isMetaDown())return;
            Entry item=tree.getItems().get(index);
            if(item.lesson()!=null){
                if(e.getCode()==KeyCode.ENTER){e.consume();select.accept(item.lesson());}
                return;
            }
            switch(e.getCode()){
                case SPACE,ENTER -> {e.consume();toggleGroup(index);}
                case LEFT,RIGHT -> {
                    e.consume();
                    if(item.open()!=(e.getCode()==KeyCode.RIGHT))toggleGroup(index);
                }
                default -> {}
            }
        });
        setCenter(tree);refresh();
    }
    /** Let long sections collapse even when their header has scrolled off screen. */
    private void updateFoldButton(){
        if(modes==null)return;
        if(observed==null || observed.getParent()==null){
            if(observed!=null)observed.positionProperty().removeListener(onScroll);
            if(!(tree.lookup(".virtual-flow") instanceof javafx.scene.control.skin.VirtualFlow<?> flow))return;
            observed=flow;
            observed.positionProperty().addListener(onScroll);
        }
        Entry at=null;
        int header=-1;
        var rows=tree.getItems();
        // Position is updated before JavaFX recycles its cells, including on a thumb drag.
        double line=tree.getFixedCellSize();
        double span=Math.max(0,rows.size()*line-observed.getHeight());
        int i=(int)Math.floor((span*observed.getPosition()+.5)/line);
        if(i>0 && !rows.isEmpty() && rows.getFirst().lesson()==null && ("算法分类".equals(modes.getValue()) || BY_METHOD.equals(modes.getValue()))){
            if(i<rows.size() && rows.get(i).lesson()!=null){
                while(i>=0 && rows.get(i).lesson()!=null)i--;
                if(i>=0 && rows.get(i).open()){header=i;at=rows.get(i);}
            }
        }
        foldIndex=header;
        if(fold.isVisible()!=(at!=null)){
            show(fold,at!=null);
            show(counts,at==null);
        }
        if(at!=null){
            String action="收起 "+at.name();
            String text=getWidth()<193 ? "" : getWidth()<235 ? "收起" : action;
            if(!text.equals(fold.getText()))fold.setText(text);
            if(!action.equals(fold.getAccessibleText()))fold.setAccessibleText(action);
            String description=action+" · "+at.detail()+" 项，当前列表共 "+counts.getText();
            if(fold.getTooltip()==null||!description.equals(fold.getTooltip().getText()))hint(fold,description);
        }
    }
    private void foldCurrentGroup(){
        updateFoldButton();
        int index=foldIndex;
        if(index<0 || index>=tree.getItems().size())return;
        tree.requestFocus();
        toggleGroup(index);
        tree.scrollTo(index);
        tree.getFocusModel().focus(index);
    }
    private Button rankShortcut(String name,String key) {
        Button b=btn(name.substring("CodeTop ".length()),()->{
            if(!BY_METHOD.equals(modes.getValue()))mode(name);
            else if(!name.equals(rankScope))changeScope(name);
        },"rank-shortcut");
        id(b,"browse-"+key);
        rankButtons.put(name,b);
        b.setMinWidth(0); b.setPrefWidth(0); b.setMaxWidth(Double.MAX_VALUE);
        HBox.setHgrow(b,Priority.ALWAYS);
        return b;
    }
    private void modeChanged(String next){
        // Keep the selected ranking when switching from a flat list to solution groups.
        if(BY_METHOD.equals(next))changeScope(rankScope.isEmpty()?ALL_TOP:rankScope);
        else changeScope(rankButtons.containsKey(next)?next:"");
    }
    private void changeScope(String scope){
        rankScope=scope;
        foldedMatches.clear();
        updateRankButtons();
        refresh();
        if(!tree.getItems().isEmpty())tree.scrollTo(0);
    }
    private void updateRankButtons(){
        boolean grouped=BY_METHOD.equals(modes.getValue());
        rankButtons.forEach((name,b)->{
            boolean active=name.equals(rankScope);
            b.pseudoClassStateChanged(CURRENT,active);
            String action=name+" · "+(grouped?BY_METHOD:"按名次浏览");
            b.setAccessibleText(action+(active?" · 已选中":""));
            hint(b,action+(grouped?"，保留当前搜索和筛选条件。":"。在下拉框选“按最优解分类”可按方法分组。"));
        });
    }
    private static int sizeClass(double w){return w<183?0:w<205?1:w<233?2:3;}
    private void toggleFilters(){show(filters,!filters.isVisible());}
    private void clearFilters(){
        changing=true;
        for(var c:List.of(topic,difficulty,level)) c.getSelectionModel().selectFirst();
        changing=false;refresh();
    }
    private boolean searchingMethods(){return BY_METHOD.equals(modes.getValue())&&!search.getText().isBlank();}
    private void addGroup(List<Entry> rows,String name,List<Entry> children){
        boolean open=searchingMethods()?!foldedMatches.contains(name):openGroups().contains(name);
        rows.add(Entry.group(name,children,open));
        if(open)rows.addAll(children);
    }
    private void toggleGroup(int index){
        var rows=tree.getItems();
        if(changing||index<0||index>=rows.size())return;
        Entry item=rows.get(index);
        if(item.lesson()!=null)return;
        boolean open=!item.open();
        // Only fold matches for this query. Clearing search restores the manual choices.
        boolean searching=searchingMethods();
        var groups=searching?foldedMatches:openGroups();
        boolean remember=searching ? !open : open;
        if(remember)groups.add(item.name());else groups.remove(item.name());
        // Edit just the children of this section. Keep other sections and the current
        // course intact, even when its row is hidden by the fold.
        changing=true;
        try{
            rows.set(index,Entry.group(item.name(),item.children(),open));
            if(open)rows.addAll(index+1,item.children());
            else rows.remove(index+1,index+1+item.children().size());
            highlight();
            tree.getFocusModel().focus(index);
            keepHeaderVisible(index,open);
        }finally{changing=false;}
    }
    private void keepHeaderVisible(int index,boolean open){
        // Removing the final children can leave the last row just below the
        // viewport. Scroll only the missing pixels and leave one child visible
        // on expansion when there is room for both rows.
        tree.layout();
        if(!(tree.lookup(".virtual-flow") instanceof javafx.scene.control.skin.VirtualFlow<?> flow))return;
        var cell=flow.getVisibleCell(index);
        if(cell==null){tree.scrollTo(index);return;}
        var bounds=flow.sceneToLocal(cell.localToScene(cell.getLayoutBounds()));
        double height=flow.getHeight();
        double extra=open && height>=2*tree.getFixedCellSize()?tree.getFixedCellSize():0;
        double offset=bounds.getMinY()<0?bounds.getMinY():Math.max(0,bounds.getMaxY()+extra-height);
        if(Math.abs(offset)>.1)flow.scrollPixels(offset);
    }
    private Set<String> openGroups(){return BY_METHOD.equals(modes.getValue())?methodGroups:expanded;}
    boolean usesGroupKey(KeyEvent e){
        Entry focused=tree.getFocusModel().getFocusedItem();
        if(e.getTarget()!=tree || focused==null || focused.lesson()!=null)return false;
        return switch(e.getCode()){
            case SPACE,LEFT,RIGHT,ENTER -> true;
            default -> false;
        };
    }
    private void mode(String mode){
        if (!mode.equals(modes.getValue())) modes.getSelectionModel().select(mode);
        else refresh();
    }
    void focusSearch(){search.requestFocus();search.selectAll();}
    void active(String id){current=id;highlight();}
    private void highlight(){
        boolean previous=changing;
        changing=true;
        tree.getSelectionModel().clearSelection();
        for(int i=0;i<tree.getItems().size();i++){
            Lesson l=tree.getItems().get(i).lesson();
            if(l!=null&&l.id().equals(current)){tree.getSelectionModel().select(i);break;}
        }
        if(tree.getSelectionModel().getSelectedIndex()<0)CodeTop.forProblem(current).ifPresent(e->{
            for(int i=0;i<tree.getItems().size();i++){
                var l=tree.getItems().get(i).lesson();
                if(l!=null&&e.preferred(l.id())){tree.getSelectionModel().select(i);break;}
            }
        });
        changing=previous;
    }
    static boolean member(Lesson l,String group){
        return group.equals("结构操作")?l.id().endsWith("-editor")||Set.of("avl","bst","red-black","trie","fenwick","segment-tree","compression","lru","min-stack","union-find","heap-ops").contains(CodeTop.forProblem(l.id()).map(CodeTop.Entry::originalId).orElse(l.id())):
            Arrays.asList(l.topics().split(",")).contains(group);
    }
    private List<CodeTop.Entry> rankedEntries() {
        return switch(rankScope){
            case TOP -> CodeTop.top100();
            case MIDDLE_TOP -> CodeTop.top300();
            case TOP_500 -> CodeTop.top500();
            case ALL_TOP -> CodeTop.all();
            default -> List.of();
        };
    }
    private int levelOf(Lesson l) {
        return CodeTop.forProblem(l.id()).map(CodeTop.Entry::difficulty).orElse(l.difficulty());
    }
    private boolean matchesFilters(Lesson l){
        if(difficulty.getSelectionModel().getSelectedIndex()>0&&difficulty.getSelectionModel().getSelectedIndex()!=levelOf(l))return false;
        if(level.getSelectionModel().getSelectedIndex()>0&&level.getSelectionModel().getSelectedIndex()-1!=store.mastery(l.id()))return false;
        if(topic.getSelectionModel().getSelectedIndex()>0&&!member(l,topic.getValue()))return false;
        return true;
    }
    /** Parse the query once, including when a saved lesson uses an alternative solution. */
    private Predicate<Lesson> searchFilter(String q){
        if(q.isEmpty())return l->true;
        String compact=q.replace(" ","").replace("　","");
        if(compact.equals("codetop")||compact.equals("ct"))
            return l->CodeTop.forProblem(l.id()).isPresent();
        if(compact.equals("最优解"))return l->CodeTop.forLesson(l.id()).isPresent();
        if(compact.equals("未收录")||compact.equals("ct未收录")||compact.equals("codetop未收录"))
            return l->CodeTopFrequency.of(l.id()).kind()==CodeTopFrequency.Kind.UNLISTED;
        if(compact.equals("关联")||compact.equals("关联题"))
            return l->CodeTopFrequency.of(l.id()).kind()==CodeTopFrequency.Kind.RELATED;
        if(compact.matches("(关联题?)?(出现|频度)?[0-9]+次|频度[0-9]+")){
            String value=compact.replaceAll("[^0-9]","");
            return l->{
                var f=CodeTopFrequency.of(l.id());
                return f.frequency().isPresent() && f.direct()!=compact.startsWith("关联")
                        && value.equals(Integer.toString(f.frequency().getAsInt()));
            };
        }
        if(compact.matches("(ct|top|codetop|排名)[0-9]+|(codetop)?第[0-9]+名")){
            String rank=compact.replaceAll("[^0-9]","");
            return l->{
                var f=CodeTopFrequency.of(l.id());
                return f.direct() && rank.equals(Integer.toString(f.rank().getAsInt()));
            };
        }
        if(compact.contains("·")&&compact.endsWith("次")){
            return l->{
                var f=CodeTopFrequency.of(l.id());
                return f.badge().replace(" ","").equalsIgnoreCase(compact)
                        ||f.heading().replace(" ","").equalsIgnoreCase(compact);
            };
        }
        if(compact.matches("(?:#|lc|力扣)[0-9]+")){
            String number=compact.replaceAll("[^0-9]","");
            return l->Problem.of(l).code().equals(number) && CodeTop.forProblem(l.id())
                    .map(entry->entry.key().matches("[0-9]+") || entry.key().startsWith("补充题") && !Problem.of(l).related())
                    .orElse(true);
        }
        if(compact.matches("(剑指)?offer[0-9]+(?:-?i{1,3})?|面试题[0-9]+\\.[0-9]+|补充题[0-9]+|lc[rp][0-9]+")){
            String key=compact.replace("剑指","").replace("-","");
            return l->CodeTop.forProblem(l.id()).map(e->normalize(e.key()).replace("剑指","").replace("-","").equals(key)
                    ||normalize(Problem.of(l).code()).equals(key)).orElse(false);
        }
        return l->keywords.computeIfAbsent(l.id(), ignored->indexText(l)).contains(compact);
    }
    private final Map<String,String> keywords=new HashMap<>();
    private static String normalize(String text){
        return text.toLowerCase(Locale.ROOT).replace(" ","").replace("　","");
    }
    private static String indexText(Lesson l){
        var entry=CodeTop.forProblem(l.id());
        var problem=Problem.of(l);
        var count=CodeTopFrequency.of(l.id());
        return normalize(String.join("\n",
                entry.map(e->e.preferred(l.id())?e.keywords():e.title()+" "+e.sourceTitle()).orElse(""),
                count.direct()?count.sourceTitle()+" "+count.key():"",
                l.id(),l.name(),l.topics(),l.scenario(),member(l,"结构操作")?"结构操作":"",
                "#"+problem.code(),problem.slug(),l.solution().lines().filter(line->line.contains("public ")).findFirst().orElse("")));
    }
    private String code(Lesson l) {
        Problem p=Problem.of(l);
        var entry=CodeTop.forProblem(l.id());
        if(entry.isPresent()&&entry.get().key().startsWith("补充题"))return entry.get().key();
        if(p.code().startsWith("面试题"))return p.code().substring(3).strip();
        return p.code().startsWith("LCR")?p.code():(p.related()?"↗":"#")+p.code();
    }
    private Entry entry(Lesson l){
        String title=CodeTop.forLesson(l.id()).map(CodeTop.Entry::title).orElse(l.name());
        return new Entry(title,code(l),l);
    }
    /** Exact titles take precedence over topic matches. Other results retain their rank within each group. */
    private void addRankedRows(List<Entry> rows,List<Lesson> items,String mode,String query){
        boolean grouped=BY_METHOD.equals(mode);
        Map<String,List<Entry>> categories=new LinkedHashMap<>();
        String firstCategory=null;
        // Stable partition: keep every exact title ahead of keyword hits and retain rank order on ties.
        var candidates=items.stream().map(l->CodeTop.forLesson(l.id()).orElseThrow()).toList();
        if(!query.isBlank()){
            var exact=new ArrayList<CodeTop.Entry>();
            var rest=new ArrayList<CodeTop.Entry>();
            for(var item:candidates){
                (item.matchesTitle(query)?exact:rest).add(item);
            }
            exact.addAll(rest);
            candidates=exact;
        }
        for(var item:candidates){
            Lesson lesson=item.lesson();
            List<Entry> target=grouped?categories.computeIfAbsent(item.category(),key->new ArrayList<>()):rows;
            Entry row=new Entry(item.title(),code(lesson),lesson);
            if(firstCategory==null&&!query.isBlank()&&item.matchesTitle(query))firstCategory=item.category();
            target.add(row);
        }
        if(!grouped)return;
        String exact=firstCategory;
        categories.entrySet().stream().sorted(Comparator
                .comparing((Map.Entry<String,List<Entry>> e)->!e.getKey().equals(exact))
                .thenComparingInt(e->-e.getValue().size())).forEach(e->addGroup(rows,e.getKey(),e.getValue()));
    }
    void refresh(){
        if(changing||modes==null||topic==null)return;
        changing=true;
        String mode=modes.getValue();
        String q=search.getText().strip().toLowerCase(Locale.ROOT);
        var ranking=rankedEntries();
        boolean ranked=!ranking.isEmpty();
        var candidates=ranked?ranking.stream().map(CodeTop.Entry::lesson)
                :Catalog.all().stream();
        List<Lesson> items=candidates.filter(this::matchesFilters).filter(searchFilter(q)).filter(l->switch(mode) {
            case "算法分类",BY_COUNT -> CodeTop.forProblem(l.id()).map(it->it.preferred(l.id())).orElse(true);
            case "最近学习" -> store.number("recent",l.id(),0)>0;
            case "我的收藏" -> store.flag("fav",l.id());
            case "我的笔记" -> !store.get("notes",l.id()).isBlank();
            case "到期复习" -> store.due(l.id());
            case "错题记录" -> store.number("miss",l.id(),0)>0;
            default -> true;
        }).collect(java.util.stream.Collectors.toCollection(ArrayList::new));
        List<Entry> rows=new ArrayList<>();
        if(ranked){
            addRankedRows(rows,items,mode,q);
        } else if("LeetCode 热题 100".equals(mode)) {
            for(var item:Catalog.hot())Catalog.byNumber(item.number())
                    .map(l->CodeTop.forProblem(l.id()).map(CodeTop.Entry::lesson).orElse(l)).filter(items::contains)
                    .ifPresent(l->rows.add(new Entry(item.name(),"#"+item.number(),l)));
        } else if("算法分类".equals(mode) && q.isBlank()&&topic.getSelectionModel().getSelectedIndex()==0) {
            // Variants have their own progress, but a problem should have a single main entry.
            var groups=new ArrayList<>(GROUPS);groups.addFirst("精选案例");
            for(String group:groups){
                var list=group.equals("精选案例")?Catalog.STARS.stream().map(id->CodeTop.forProblem(id).map(CodeTop.Entry::lesson).orElseGet(()->Catalog.get(id))).filter(items::contains).toList():
                        items.stream().filter(l->member(l,group))
                                .sorted(Comparator.comparingInt(this::levelOf).thenComparing(Lesson::name)).toList();
                if(list.isEmpty())continue;
                addGroup(rows,group,list.stream().map(this::entry).toList());
            }
        } else {
            if(BY_COUNT.equals(mode))items.sort(Comparator.comparingInt((Lesson l)->CodeTopFrequency.of(l.id()).order()).thenComparing(Lesson::name));
            else if("最近学习".equals(mode))items.sort(Comparator.comparingLong((Lesson l)->store.number("recent",l.id(),0)).reversed());
            else if(q.equals("ct")||q.equals("codetop")||q.equals("最优解"))items.sort(Comparator.comparingInt(l->CodeTop.forProblem(l.id()).orElseThrow().rank()));
            else if("到期复习".equals(mode))items.sort(Comparator.comparing(l->store.get("review",l.id())));
            else items.sort(Comparator.comparingInt((Lesson l)->("#"+l.leetcode()).equals(q.startsWith("#")?q:"#"+q)
                        ||l.name().equals(q)||CodeTop.forLesson(l.id()).filter(e->e.matchesTitle(q)).isPresent()?
                        (CodeTop.forLesson(l.id()).isPresent()?0:1):2)
                    .thenComparing(Lesson::name));
            items.stream().map(this::entry).forEach(rows::add);
        }
        long count="LeetCode 热题 100".equals(mode)?rows.size():items.size();
        boolean grouped="算法分类".equals(mode)||BY_COUNT.equals(mode);
        counts.setText(count+(ranked||"LeetCode 热题 100".equals(mode)?" 题":grouped?" 项":" 课"));
        hint(counts,grouped?"同一道 CodeTop 题在这里合并成一项。打开题目后可切换解法。":"当前列表中符合条件的条目数。");
        if(ranked)hint(modes,rankScope+" · "+CodeTop.DATE+" 快照\n"+(BY_METHOD.equals(mode)?"点下方按钮切换范围，组内按名次排列。":"选“按最优解分类”可在当前范围内分组。")+"\n输入 ct20 定位第 20 名，#92 查询力扣题号，276次 按次数筛选。");
        else hint(modes,"CodeTop 总榜 · "+CodeTop.DATE+" 快照\n按出现次数先列直接匹配的题目，再列关联题和未收录课程。绿色标出已收录的最优解。");
        search.setPromptText(ranked?"题名 / ct"+ranking.size()+" / 次数":"算法、题号或 ct500");
        tree.getItems().setAll(rows);tree.refresh();
        highlight();changing=false;
    }
}
