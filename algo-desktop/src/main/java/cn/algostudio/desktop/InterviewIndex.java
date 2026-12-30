package cn.algostudio.desktop;

import cn.algostudio.storage.Store;
import javafx.css.PseudoClass;
import javafx.geometry.Pos;
import javafx.scene.control.*;
import javafx.scene.layout.*;
import java.util.*;
import java.util.function.Consumer;
import static cn.algostudio.desktop.Fx.*;
import static cn.algostudio.desktop.InterviewLesson.Track;

/** A separate index keeps handbook frequency and progress out of the CodeTop rankings. */
final class InterviewIndex extends VBox {
    private static final PseudoClass ON=PseudoClass.getPseudoClass("chosen");
    private final Store store;
    private final Consumer<InterviewLesson> open;
    private final Button backend,sql;
    private final HBox tracks=row(3),ranks=row(3);
    private final Map<Track,Button> groups=new EnumMap<>(Track.class);
    private final Map<String,Button> priorities=new LinkedHashMap<>();
    private final TextField search=id(new TextField(),"interview-search");
    private final ListView<InterviewLesson> list=id(new ListView<>(),"interview-list");
    private final Label total=label("","dim","small"),progress=label("","green","small");
    private final ProgressBar bar=new ProgressBar();
    private boolean updating;
    private String priority="全部";
    private Track track=Track.BACKEND,lastSql=Track.QUERY;
    private InterviewLesson current;

    InterviewIndex(Store store,Consumer<InterviewLesson> open){
        this.store=store;this.open=open;
        style(this,"interview-index");setMinWidth(212);setPrefWidth(251);setMaxWidth(310);
        backend=segment("后端手写","backend",()->choose(Track.BACKEND));
        sql=segment("SQL 题库","sql",()->choose(lastSql));
        for(var group:List.of(Track.QUERY,Track.TRANSACTION,Track.ORAL)){
            var button=segment(group.tab+" "+lessons(group).size(),group.name().toLowerCase(Locale.ROOT),()->choose(group));
            hint(button,group.name);
            groups.put(group,button);tracks.getChildren().add(button);
        }
        for(String p:List.of("全部","P0","P1","P2")){
            var b=segment(p,"rank-"+p,()->{priority=p;filter();});
            hint(b,p.equals("全部")?"不限手册分级":p+" · 沿用手册的面经分级，各题库分别统计");
            priorities.put(p,b);ranks.getChildren().add(b);
        }
        search.setMinWidth(0);HBox.setHgrow(search,Priority.ALWAYS);
        var clear=icon("erase","清空搜索和分级",()->{priority="全部";search.clear();filter();});
        var field=style(row(2,glyph("search"),search,clear),"search-area");
        search.textProperty().addListener((o,a,b)->{if(!updating)filter();});
        search.setOnAction(e->{if(!list.getItems().isEmpty())select(list.getItems().getFirst());});
        list.setFixedCellSize(63);list.setMinHeight(40);
        list.setPlaceholder(para("本栏没有匹配的题目\n试试其他关键词或分级","muted"));
        list.setCellFactory(v->new LessonCell());
        list.getSelectionModel().selectedItemProperty().addListener((o,b,v)->{
            if(v!=null&&!updating)select(v);
        });
        bar.setMaxWidth(Double.MAX_VALUE);
        var head=style(new VBox(8,row(4,backend,sql),tracks,field,ranks,row(4,total,spacer(),progress),bar),"interview-index-head");
        getChildren().addAll(head,list);VBox.setVgrow(list,Priority.ALWAYS);
    }
    private static Button segment(String text,String key,Runnable click){
        Button b=id(btn(text,click,"interview-pick"),"interview-"+key);
        b.setMinWidth(0);b.setPrefWidth(0);b.setMaxWidth(Double.MAX_VALUE);HBox.setHgrow(b,Priority.ALWAYS);
        return b;
    }
    private static List<InterviewLesson> lessons(Track scope){
        return InterviewLesson.all().stream().filter(l->l.track()==scope).toList();
    }
    void start(){
        var lesson=InterviewLesson.find(store.get("interview","last"));
        if(lesson==null)lesson=InterviewLesson.all().getFirst();
        var sqlLesson=InterviewLesson.find(store.get("interview","lastSQL"));
        if(sqlLesson!=null&&sqlLesson.sql())lastSql=sqlLesson.track();
        jump(lesson);
    }
    private void choose(Track next){
        if(next==track)return;
        var item=InterviewLesson.find(store.get("interview","last-"+next));
        jump(item==null||item.track()!=next?lessons(next).getFirst():item);
    }
    void jump(InterviewLesson item){
        updating=true;
        track=item.track();if(item.sql())lastSql=track;
        priority="全部";search.clear();
        search.setPromptText("搜索"+track.tab+"题目");
        list.setFixedCellSize(track==Track.ORAL?77:63);
        show(tracks,item.sql());
        backend.pseudoClassStateChanged(ON,!item.sql());
        sql.pseudoClassStateChanged(ON,item.sql());
        groups.forEach((g,b)->b.pseudoClassStateChanged(ON,g==track));
        updating=false;
        filter();
        select(item);list.scrollTo(item);
    }
    private void select(InterviewLesson item){
        updating=true;
        current=item;
        list.getSelectionModel().select(item);
        store.put("interview","last",item.id());
        store.put("interview","last-"+track,item.id());
        if(item.sql())store.put("interview","lastSQL",item.id());
        updating=false;open.accept(item);
    }
    private void filter(){
        updating=true;
        priorities.forEach((p,b)->b.pseudoClassStateChanged(ON,priority.equals(p)));
        var matches=lessons(track).stream().filter(l->priority.equals("全部")||l.priority().equals(priority))
                .filter(l->l.matches(search.getText())).toList();
        list.getItems().setAll(matches);
        if(matches.contains(current))list.getSelectionModel().select(current);
        else list.getSelectionModel().clearSelection();
        if(!matches.isEmpty())list.scrollTo(0);
        updating=false;
        refreshProgress();
    }
    void next(){
        List<InterviewLesson> items=list.getItems();
        if(items.isEmpty()){search.requestFocus();return;}
        int i=(items.indexOf(current)+1)%items.size();
        select(items.get(i));list.scrollTo(i);
    }
    void focusSearch(){search.requestFocus();search.selectAll();}
    void refreshProgress(){
        var group=lessons(track);
        long done=group.stream().filter(l->store.flag("interview-done",l.id())).count();
        progress.setText("已学 "+done+" / "+group.size());
        total.setText("显示 "+list.getItems().size()+" 题");
        if(track==Track.QUERY){
            long passed=group.stream().filter(l->store.flag("interview-sql-pass",l.id())).count();
            total.setText("显示 "+list.getItems().size()+" 题 · 通过 "+passed);
            hint(total,"本栏中自己的 SQL 曾通过两组样例的题数。试跑参考不计入。");
        }else total.setTooltip(null);
        bar.setProgress((double)done/group.size());
        hint(progress,"当前分栏手动标为已学的题目数量");
        list.refresh();
    }
    private final class LessonCell extends ListCell<InterviewLesson>{
        @Override protected void updateItem(InterviewLesson l,boolean empty){
            super.updateItem(l,empty);setText(null);setGraphic(null);
            if(empty||l==null){setTooltip(null);setAccessibleText(null);return;}
            var n=label(l.number(),"mono","muted","small");
            n.setMinWidth(USE_PREF_SIZE);
            var name=label(l.title(),"interview-list-title");
            name.setWrapText(l.track()==Track.ORAL);
            name.setMaxWidth(Double.MAX_VALUE);HBox.setHgrow(name,Priority.ALWAYS);
            var tag=label(l.priority(),"interview-grade",l.priority().toLowerCase(Locale.ROOT));
            tag.setMinWidth(USE_PREF_SIZE);
            var about=label(l.topic(),"muted","small");
            about.setMaxWidth(Double.MAX_VALUE);HBox.setHgrow(about,Priority.ALWAYS);
            var done=store.flag("interview-done",l.id());
            boolean passed=l.track()==Track.QUERY&&store.flag("interview-sql-pass",l.id());
            var mark=label(passed?"✓ 通过":done?"✓ 已学":l.steps().size()+" 步",done||passed?"green":"muted","small");
            mark.setMinWidth(USE_PREF_SIZE);
            var body=new VBox(5,row(7,n,name),row(7,tag,about,mark));
            body.setAlignment(Pos.CENTER_LEFT);
            body.prefWidthProperty().bind(list.widthProperty().subtract(48));body.maxWidthProperty().bind(body.prefWidthProperty());
            setGraphic(body);
            String desc=l.number()+"  "+l.title()+"\n"+l.priority()+"  ·  "+l.topic()+"  ·  "+l.frequency();
            setAccessibleText(desc+(done?"，已学":"")+(passed?"，两组通过":""));
            hint(this,desc+"\n"+l.prompt()+(passed?"\n自己的查询已通过两组样例。":""));
        }
    }
}
