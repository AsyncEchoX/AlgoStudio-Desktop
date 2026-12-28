package cn.algostudio.desktop;
import cn.algostudio.storage.Store;
import cn.algostudio.library.CodeTop;
import cn.algostudio.library.Catalog;
import cn.algostudio.library.CodeTopFrequency;
import cn.algostudio.core.Lesson;

import javafx.application.Platform;
import javafx.scene.Scene;
import javafx.scene.layout.StackPane;
import javafx.event.ActionEvent;
import javafx.scene.control.*;

import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicReference;

/** Optional isolated JavaFX test of the actual search field, grouped results and rendered rank labels. */
public final class RankUiAudit {
    private static void check(boolean b,String msg){if(!b)throw new AssertionError(msg);}
    private static List<?> rows(Sidebar sb){return List.copyOf(sb.tree.getItems());}
    private static List<?> query(Sidebar sb,String q){sb.search.setText(q);return rows(sb);}
    private static void layout(StackPane root){root.applyCss();root.layout();root.applyCss();root.layout();}
    @SuppressWarnings("unchecked")
    private static void audit(Path dir, Path report) throws Exception {
        var tsv=new StringBuilder("rank\tfrequency\tpreferred_id\tmatching_rows\ttitle_matches\ttheme\twidth\tbadge_width\tright_margin\tstatus\n");
        var selected=new AtomicReference<Lesson>();
        try(var store=new Store(dir.resolve("test.db"))){
            var bar=new Sidebar(store,selected::set,()->{});
            var root=new StackPane(bar);root.getStyleClass().add("studio");
            var scene=new Scene(root,240,710);
            scene.getStylesheets().add(RankUiAudit.class.getResource("/studio.css").toExternalForm());
            root.resize(240,710);layout(root);
            var mode=(ComboBox<String>)bar.lookup("#course-mode");
            mode.setValue("CodeTop 100");bar.refresh();layout(root);
            var all=rows(bar);check(all.size()==100,"rank count "+all.size());
            var entries=CodeTop.all();check(entries.size()==100,"mapping");
            var values=new TreeMap<Integer,List<Object>>();
            var added=new ArrayList<>();
            var groups=new HashSet<String>();
            for(var e:entries){
                Object row=all.get(e.rank()-1);
                values.computeIfAbsent(e.frequency(),x->new ArrayList<>()).add(row);
                if(e.added())added.add(row);
                groups.add(e.category());
            }
            for(var p:values.entrySet()){
                int f=p.getKey();
                for(var q:List.of(f+"次","出现 "+f+" 次","频度 "+f))
                    check(p.getValue().equals(query(bar,q)),"frequency "+q);
            }
            System.out.println("Tested "+values.size()+" distinct frequencies with 3 query formats each, ties "+values.values().stream().filter(x->x.size()>1).count()+", kept rank order");
            int renders=0,rankSearches=0;double minMargin=10000;
            for(var e:entries){
                int i=e.rank()-1;
                Object row=all.get(i);
                for(var q:List.of("ct"+e.rank(),"第 "+e.rank()+" 名",e.badge(),e.heading())){
                    check(query(bar,q).equals(List.of(row)),"rank "+q);rankSearches++;
                }
                selected.set(null);
                bar.search.fireEvent(new ActionEvent());
                check(selected.get()!=null&&e.preferred(selected.get().id()),"open rank "+e.rank());
                var byTitle=query(bar,e.sourceTitle());
                check(byTitle.contains(row),"source name "+e.rank());
                check(byTitle.getFirst().equals(row),"source name must be first "+e.rank());
                for(String title:List.of(e.title(),e.title().replace(" ",""),e.sourceTitle().replace(" ","")))
                    check(query(bar,title).getFirst().equals(row),"title "+title);
                query(bar,"ct"+e.rank());
                for(int j=0;j<3;j++){
                    root.getStyleClass().removeAll("light","beige");
                    if(j>0)root.getStyleClass().add("light");
                    if(j==2)root.getStyleClass().add("beige");
                    for(int w:new int[]{165,235,340}){
                        root.resize(w,710);layout(root);
                        check(Math.abs(bar.getWidth()-w)<1,"requested sidebar width "+w);
                        var cell=(ListCell<?>)bar.tree.lookupAll(".list-cell").stream().filter(x->x instanceof ListCell<?> c&&c.getIndex()==0&&!c.isEmpty()).findFirst().orElseThrow();
                        check(cell.isVisible()&&cell.getItem().equals(row),"first row "+e.rank());
                        var badge=(Label)cell.lookup(".ct-badge");
                        check(badge!=null&&badge.isVisible()&&badge.getText().equals(e.badge())&&badge.getAccessibleText().contains(e.heading()),"badge "+e.rank());
                        var box=badge.localToScene(badge.getBoundsInLocal());
                        var viewport=bar.tree.localToScene(bar.tree.getBoundsInLocal());
                        var margin=viewport.getMaxX()-box.getMaxX();
                        minMargin=Math.min(margin,minMargin);
                        check(badge.getWidth()>60&&badge.getWidth()+1>=badge.prefWidth(-1)&&margin>=0&&box.getMinX()>viewport.getMinX(),"clipped "+e.rank()+" "+w+" "+badge.getWidth()+" margin "+margin);
                        renders++;
                        tsv.append(String.format(Locale.ROOT,"%d\t%d\t%s\t%d\t%d\t%s\t%d\t%.1f\t%.1f\tPASS\n",e.rank(),e.frequency(),e.lessonId(),
                            values.get(e.frequency()).size(),byTitle.size(),List.of("黑色","白色","米色").get(j),w,badge.getWidth(),margin));
                    }
                }
                if(e.rank()%20==0)System.out.println("Ranks "+e.rank()+" badges "+renders);
            }
            bar.search.clear();mode.setValue("CodeTop 新增 26");bar.refresh();
            check(added.size()==26&&rows(bar).equals(added),"added mode");
            for(var e:entries)if(e.added()){
                check(query(bar,e.sourceTitle()).getFirst().equals(all.get(e.rank()-1)),"added exact title "+e.rank());
            }
            bar.search.clear();
            mode.setValue("按最优解分类");bar.refresh();List<?> grouped=query(bar,"ct");
            check(grouped.size()==136&&grouped.containsAll(all)&&groups.size()==36,"category membership");
            for(var e:entries){
                check(query(bar,e.sourceTitle()).get(1).equals(all.get(e.rank()-1)),"category exact "+e.rank());
                var r=query(bar,"ct"+e.rank());
                check(r.size()==2&&r.get(1).equals(all.get(e.rank()-1)),"category by rank "+e.rank());
                layout(root);
                var group=(ListCell<?>)bar.tree.lookupAll(".list-cell").stream().filter(x->x instanceof ListCell<?> c&&c.getIndex()==0&&!c.isEmpty()).findFirst().orElseThrow();
                check(group.lookupAll(".label").stream().anyMatch(x->e.category().equals(((Label)x).getText())),"category "+e.rank());
            }
            check(renders==900&&rankSearches==400,"incomplete badge checks");
            System.out.println("PASS: "+rankSearches+" rank and badge queries; "+renders+" rendered badges; 36 categories; 26 new; min margin "+minMargin);
            Files.writeString(report,tsv.toString());
            bar.search.clear();mode.setValue("按出现次数");bar.refresh();
            var listed=rows(bar);
            var expected=Catalog.all().stream().filter(l->CodeTop.forProblem(l.id()).map(it->it.preferred(l.id())).orElse(true))
                    .sorted(Comparator.comparingInt((Lesson l)->CodeTopFrequency.of(l.id()).order()).thenComparing(Lesson::name)).toList();
            check(listed.size()==189&&listed.size()==expected.size()&&listed.subList(0,100).equals(all),"all question order");
            var extra=new StringBuilder("lesson\tkind\tkey\trank\tfrequency\ttheme\twidth\tbadge_width\tright_margin\tstatus\n");
            int total=0;
            for(int i=100;i<expected.size();i++){
                var lesson=expected.get(i);
                var f=CodeTopFrequency.of(lesson.id());
                var row=listed.get(i);
                check(query(bar,f.badge()).contains(row)&&query(bar,f.heading()).contains(row),"badge query "+lesson.id());
                if(f.direct()){
                    check(query(bar,"ct"+f.rank().getAsInt()).contains(row),"rank query "+lesson.id());
                    check(query(bar,f.sourceTitle()).contains(row),"source title "+lesson.id());
                    check(query(bar,f.frequency().getAsInt()+"次").contains(row),"frequency "+lesson.id());
                }else if(f.frequency().isPresent()){
                    check(!query(bar,"ct"+f.rank().getAsInt()).contains(row),"association leaked "+lesson.id());
                    check(query(bar,"关联 "+f.frequency().getAsInt()+"次").contains(row),"reference "+lesson.id());
                }else check(query(bar,"未收录").contains(row),"unknown "+lesson.id());
                int target=query(bar,lesson.name()).indexOf(row);
                check(target>=0,"lesson title "+lesson.id());
                bar.tree.scrollTo(target);
                for(String theme:List.of("黑色","白色","米色")){
                    root.getStyleClass().removeAll("light","beige");
                    if(!theme.equals("黑色"))root.getStyleClass().add("light");
                    if(theme.equals("米色"))root.getStyleClass().add("beige");
                    for(int w:new int[]{165,235,340}){
                        root.resize(w,710);layout(root);
                        var cell=(ListCell<?>)bar.tree.lookupAll(".list-cell").stream()
                            .filter(x->x instanceof ListCell<?> c&&c.getIndex()==target&&!c.isEmpty()).findFirst().orElseThrow();
                        var badge=(Label)cell.lookup(".ct-badge");
                        check(cell.getItem().equals(row)&&cell.isVisible()&&badge.getText().equals(f.badge())
                                &&badge.getAccessibleText().contains(f.heading()),"extra badge "+lesson.id());
                        var box=badge.localToScene(badge.getBoundsInLocal());
                        var viewport=bar.tree.localToScene(bar.tree.getBoundsInLocal());
                        double margin=viewport.getMaxX()-box.getMaxX();
                        check(badge.getWidth()+1>=badge.prefWidth(-1)&&margin>=0&&box.getMinX()>viewport.getMinX(),
                                "clipped extra "+lesson.id()+" "+w+" "+margin);
                        extra.append(String.format(Locale.ROOT,"%s\t%s\t%s\t%s\t%s\t%s\t%d\t%.1f\t%.1f\tPASS\n",
                                lesson.id(),f.kind(),f.key(),f.rank().isPresent()?f.rank().getAsInt():"-",
                                f.frequency().isPresent()?f.frequency().getAsInt():"-",theme,w,badge.getWidth(),margin));
                        total++;
                    }
                }
            }
            check(total==801,"incomplete additional badge checks");
            Files.writeString(report.resolveSibling("extra-rank-ui.tsv"),extra.toString());
            System.out.println("PASS: 89 further lessons, "+total+" badges, including related and unavailable counts");
        }
    }
    public static void main(String[] args)throws Exception{
        Path report=Path.of(args[0]).toAbsolutePath();
        Files.createDirectories(report.getParent());
        var profile=Files.createTempDirectory(report.getParent(),"ct-search-");
        System.setProperty("algostudio.home",profile.toString());
        var t=new FutureTask<>(()->{audit(profile,report);return true;});
        Platform.startup(()->{Platform.setImplicitExit(false);Platform.runLater(t);});
        try{t.get(360,TimeUnit.SECONDS);}finally{Platform.exit();}
    }
}
