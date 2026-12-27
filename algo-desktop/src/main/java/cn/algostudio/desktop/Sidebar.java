package cn.algostudio.desktop;

import cn.algostudio.core.Lesson;
import cn.algostudio.library.Catalog;
import cn.algostudio.library.Problem;
import cn.algostudio.storage.Store;
import javafx.css.PseudoClass;
import javafx.geometry.Insets;
import javafx.scene.control.*;
import javafx.scene.layout.*;
import java.util.*;
import java.util.function.*;
import static cn.algostudio.desktop.Fx.*;

final class Sidebar extends BorderPane {
    static final List<String> GROUPS=List.of("结构操作","基础算法","数组与双指针","滑动窗口","链表","栈队列与堆","二叉树","递归与回溯","贪心","动态规划","图论","进阶数据结构","技巧");
    private static final List<String> MODES=List.of("算法分类","LeetCode 热题 100","最近学习","我的收藏","我的笔记","到期复习","错题记录");
    private static final List<String> DIFF=List.of("全部难度","简单","中等","困难");
    private record Entry(String name,String detail,Lesson lesson){}
    private static final PseudoClass GROUP=PseudoClass.getPseudoClass("group");
    final TextField search=new TextField();
    final ListView<Entry> tree=new ListView<>();
    private final Label counts=label("","dim");
    private final Set<String> expanded=new HashSet<>(List.of("精选案例"));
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
        id(tree,"course-list");
        search.setPromptText("算法、题号或关键词");search.setMinWidth(25);id(search,"search");
        HBox.setHgrow(search,Priority.ALWAYS);
        HBox field=style(row(2,glyph("search"),search),"search-area");hint(search,"Ctrl+F · Enter 打开首个结果");
        search.textProperty().addListener((o,a,b)->refresh());
        search.setOnAction(e->tree.getItems().stream().filter(t->t.lesson()!=null).findFirst().ifPresent(this::activate));
        modes=combo(MODES,MODES.getFirst(),s->refresh());modes.setMaxWidth(Double.MAX_VALUE);
        HBox.setHgrow(modes,Priority.ALWAYS);
        var view=icon("input","筛选知识点、难度和掌握程度",this::toggleFilters);
        var levels=new ArrayList<>(Store.LEVELS);levels.addFirst("全部掌握程度");
        var topics=new ArrayList<>(GROUPS);topics.addFirst("全部知识点");
        difficulty=combo(DIFF,DIFF.getFirst(),s->refresh());level=combo(levels,levels.getFirst(),s->refresh());
        topic=combo(topics,topics.getFirst(),s->refresh());
        for(var c:List.of(topic,difficulty,level))c.setMaxWidth(Double.MAX_VALUE);
        filters=new VBox(5,topic,difficulty,level,btn("清空筛选",this::clearFilters,"flat","small"));
        show(filters,false);
        var actions=row(3,icon("clock","最近学习",()->mode(2)),icon("star","我的收藏",()->mode(3)),
                icon("note","我的笔记",()->mode(4)),icon("calendar","复习计划",plans),spacer(),counts);
        var top=style(new VBox(9,field,row(4,modes,view),filters,actions),"sidebar-top");
        setTop(top);
        tree.setPlaceholder(para("没有匹配的课程\n试试其他关键词或筛选条件","muted"));
        tree.setMinHeight(50);tree.setFixedCellSize(34);
        tree.setCellFactory(l->new ListCell<>() {
            @Override protected void updateItem(Entry entry,boolean empty) {
                super.updateItem(entry,empty);
                setText(null);setGraphic(null);setTooltip(null);pseudoClassStateChanged(GROUP,false);
                if(empty||entry==null)return;
                Lesson lesson=entry.lesson();
                boolean group=lesson==null;
                pseudoClassStateChanged(GROUP,group);
                Label name=label(entry.name(),group?"bold":"course-name");
                name.setMaxWidth(Double.MAX_VALUE);HBox.setHgrow(name,Priority.ALWAYS);
                HBox line;
                if(group){
                    line=row(6,glyph(expanded.contains(entry.name())?"down":"next"),name,label(entry.detail(),"dim"));
                }else{
                    var dot=label(store.flag("fav",lesson.id())?"★":"●",store.flag("fav",lesson.id())?"gold":
                            switch(lesson.difficulty()){case 1->"green";case 2->"gold";default->"red";});
                    dot.setStyle("-fx-font-size:"+(store.flag("fav",lesson.id())?"12px":"8px"));
                    dot.setMinWidth(11);
                    var detail=label(entry.detail(),"dim","mono"); detail.setMinWidth(USE_PREF_SIZE);
                    line=row(6,dot,name,detail); line.setPadding(new Insets(0,0,0,7));
                    hint(this,lesson.name()+" · "+DIFF.get(lesson.difficulty())+" · "+Store.LEVELS.get(store.mastery(lesson.id()))+"\n"+lesson.scenario());
                }
                line.prefWidthProperty().bind(tree.widthProperty().subtract(44));
                setGraphic(line);
            }
        });
        tree.getSelectionModel().selectedItemProperty().addListener((o,a,b)->{if(!changing && b!=null)activate(b);});
        tree.setOnKeyPressed(e->{if(e.getCode()==javafx.scene.input.KeyCode.ENTER&&tree.getSelectionModel().getSelectedItem()!=null)activate(tree.getSelectionModel().getSelectedItem());});
        setCenter(tree);refresh();
    }
    private void toggleFilters(){show(filters,!filters.isVisible());}
    private void clearFilters(){
        changing=true;
        for(var c:List.of(topic,difficulty,level)) c.getSelectionModel().selectFirst();
        changing=false;refresh();
    }
    private void activate(Entry item){
        if(item.lesson()!=null){select.accept(item.lesson());return;}
        if(!expanded.add(item.name()))expanded.remove(item.name());
        refresh();
    }
    private void mode(int mode){modes.getSelectionModel().select(mode);refresh();}
    void focusSearch(){search.requestFocus();search.selectAll();}
    void active(String id){current=id;highlight();}
    private void highlight(){
        changing=true;
        tree.getSelectionModel().clearSelection();
        for(int i=0;i<tree.getItems().size();i++){
            Lesson l=tree.getItems().get(i).lesson();
            if(l!=null&&l.id().equals(current)){tree.getSelectionModel().select(i);break;}
        }
        changing=false;
    }
    static boolean member(Lesson l,String group){
        return group.equals("结构操作")?l.id().endsWith("-editor")||Set.of("avl","bst","red-black","trie","fenwick","segment-tree","compression","lru","min-stack","union-find","heap-ops").contains(l.id()):
            Arrays.asList(l.topics().split(",")).contains(group);
    }
    private boolean matches(Lesson l,String q){
        if(difficulty.getSelectionModel().getSelectedIndex()>0&&difficulty.getSelectionModel().getSelectedIndex()!=l.difficulty())return false;
        if(level.getSelectionModel().getSelectedIndex()>0&&level.getSelectionModel().getSelectedIndex()-1!=store.mastery(l.id()))return false;
        if(topic.getSelectionModel().getSelectedIndex()>0&&!member(l,topic.getValue()))return false;
        var problem=Problem.of(l);
        String tokens=l.id()+l.name()+l.topics()+" "+l.scenario()+" "+(member(l,"结构操作")?"结构操作":"")+" #"+problem.number()+" "+problem.slug()+" "+l.solution().lines().filter(s->s.contains("public ")).findFirst().orElse("");
        return tokens.toLowerCase(Locale.ROOT).contains(q);
    }
    private Entry entry(Lesson l){return new Entry(l.name(),(Problem.of(l).related()?"↗":"#")+Problem.of(l).number(),l);}
    void refresh(){
        if(changing||modes==null||topic==null)return;
        changing=true;
        int mode=modes.getSelectionModel().getSelectedIndex();
        String q=search.getText().strip().toLowerCase(Locale.ROOT);
        List<Lesson> items=Catalog.all().stream().filter(l->matches(l,q)).filter(l->switch(mode) {
            case 2 -> store.number("recent",l.id(),0)>0;
            case 3 -> store.flag("fav",l.id());
            case 4 -> !store.get("notes",l.id()).isBlank();
            case 5 -> store.due(l.id());
            case 6 -> store.number("miss",l.id(),0)>0;
            default -> true;
        }).collect(java.util.stream.Collectors.toCollection(ArrayList::new));
        List<Entry> rows=new ArrayList<>();
        if(mode==1) {
            for(var item:Catalog.hot())Catalog.byNumber(item.number()).filter(items::contains)
                    .ifPresent(l->rows.add(new Entry(item.name(),"#"+item.number(),l)));
        } else if(mode==0 && q.isBlank()&&topic.getSelectionModel().getSelectedIndex()==0) {
            var groups=new ArrayList<>(GROUPS);groups.addFirst("精选案例");
            for(String group:groups){
                var list=group.equals("精选案例")?Catalog.STARS.stream().map(Catalog::get).filter(items::contains).toList():
                        items.stream().filter(l->member(l,group))
                                .sorted(Comparator.comparingInt(Lesson::difficulty).thenComparing(Lesson::name)).toList();
                if(list.isEmpty())continue;
                rows.add(new Entry(group,String.valueOf(list.size()),null));
                if(expanded.contains(group))list.stream().map(this::entry).forEach(rows::add);
            }
        } else {
            if(mode==2)items.sort(Comparator.comparingLong((Lesson l)->store.number("recent",l.id(),0)).reversed());
            else if(mode==5)items.sort(Comparator.comparing(l->store.get("review",l.id())));
            else items.sort(Comparator.comparingInt((Lesson l)->("#"+l.leetcode()).equals("#"+q)||l.name().equals(q)?0:1)
                    .thenComparing(Lesson::name));
            items.stream().map(this::entry).forEach(rows::add);
        }
        counts.setText((mode==1?rows.size():items.size())+" 课");
        tree.getItems().setAll(rows);tree.refresh();
        highlight();changing=false;
    }
}
