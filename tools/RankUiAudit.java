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
            scene.getStylesheets().addAll(Fx.stylesheets());
            root.resize(240,710);layout(root);
            var mode=(ComboBox<String>)bar.lookup("#course-mode");
            var entries=CodeTop.all();
            check(entries.size()==CodeTop.LIMIT,"mapping");
            for(int cap:List.of(100,300,500)){
                var shortcut=(Button)bar.lookup("#browse-ct"+cap);
                check(shortcut!=null&&shortcut.getAccessibleText().contains("CodeTop "+cap),"missing shortcut "+cap);
                shortcut.fire();layout(root);
                check(mode.getValue().equals("CodeTop "+cap)&&rows(bar).size()==cap,"scope "+cap);
                check(query(bar,"ct"+cap).size()==1&&query(bar,"ct"+(cap+1)).isEmpty(),"boundary "+cap);
                bar.search.clear();
                for(int width:List.of(165,190,235,340)){
                    root.resize(width,710);layout(root);
                    for(int label:List.of(100,300,500)){
                        Button btn=(Button)bar.lookup("#browse-ct"+label);
                        var bb=btn.localToScene(btn.getBoundsInLocal());
                        check(btn.isVisible()&&bb.getMinX()>=0&&bb.getMaxX()<=width+1,"shortcut edge "+label+" at "+width);
                        var text=(javafx.scene.text.Text)btn.lookup(".text");
                        check(text!=null&&text.getText().equals(Integer.toString(label)),"shortcut text "+label+" at "+width);
                        check(btn.getPseudoClassStates().contains(javafx.css.PseudoClass.getPseudoClass("current"))==(cap==label),"shortcut state "+label);
                    }
                }
            }
            mode.setValue("CodeTop 全榜");bar.refresh();
            var all=rows(bar);
            check(all.size()==entries.size(),"rank count "+all.size());
            var values=new TreeMap<Integer,List<Object>>();
            var groups=new HashSet<String>();
            for(var e:entries){
                Object row=all.get(e.rank()-1);
                values.computeIfAbsent(e.frequency(),x->new ArrayList<>()).add(row);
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
                for(String title:List.of(e.sourceTitle(),e.title(),e.title().replace(" ",""),e.sourceTitle().replace(" ",""))){
                    var exact=entries.stream().filter(it->it.matchesTitle(title)).map(it->all.get(it.rank()-1)).toList();
                    var hits=query(bar,title);
                    check(hits.size()>=exact.size() && hits.subList(0,exact.size()).equals(exact),"exact titles "+e.rank()+" "+title);
                }
                check(query(bar,e.key()).contains(row),"CodeTop key "+e.key());
                var code=cn.algostudio.library.Problem.of(e.lesson()).code();
                if (code.startsWith("LCR")||code.startsWith("LCP")||code.startsWith("面试题"))
                    check(query(bar,code).contains(row),"linked number "+code);
                if (e.key().matches("[0-9]+")) {
                    check(query(bar,"#"+code).contains(row),"LC number "+code);
                    if (!e.key().equals(code))
                        check(!query(bar,"#"+e.key()).contains(row),"wrong LC number "+e.key());
                }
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
            bar.search.clear();
            mode.setValue("算法分类");bar.refresh();
            check(query(bar,"ct").equals(all),"all ranked problems must also be available under algorithm categories");
            for(var e:entries){
                var lesson=e.lesson();
                check(Sidebar.GROUPS.stream().anyMatch(g->!g.equals("结构操作")&&Sidebar.member(lesson,g)),"orphan "+e.rank());
                check(query(bar,"ct"+e.rank()).equals(List.of(all.get(e.rank()-1))),"unfiltered rank "+e.rank());
            }
            bar.search.clear();
            check(mode.getItems().stream().noneMatch(s->s.contains("新增")),"retired filter");
            var groupRanks=(CheckBox)bar.lookup("#group-ranked");
            for(int cap:List.of(100,300,500,CodeTop.LIMIT)){
                mode.setValue(cap==CodeTop.LIMIT?"CodeTop 全榜":"CodeTop "+cap);bar.refresh();
                check(groupRanks.isVisible()&&!groupRanks.isSelected(),"rank mode "+cap);
                groupRanks.fire();
                var filtered=query(bar,"ct");
                int categories=(int)entries.stream().limit(cap).map(CodeTop.Entry::category).distinct().count();
                check(filtered.size()==cap+categories&&filtered.containsAll(all.subList(0,cap)),"grouped membership "+cap);
                check(query(bar,"ct"+(cap+1)).isEmpty(),"upper bound "+cap);
                var last=query(bar,"ct"+cap);
                check(last.size()==2&&last.get(1).equals(all.get(cap-1)),"group endpoint "+cap);
                bar.search.clear();groupRanks.fire();
                check(rows(bar).equals(all.subList(0,cap)),"rank order restored "+cap);
            }
            bar.search.clear();
            mode.setValue("按最优解分类");bar.refresh();List<?> grouped=query(bar,"ct");
            check(grouped.size()==all.size()+groups.size()&&grouped.containsAll(all),"category membership");
            for(var e:entries){
                var hits=query(bar,e.sourceTitle());
                var first=entries.stream().filter(it->it.matchesTitle(e.sourceTitle())).findFirst().orElseThrow();
                check(hits.get(1).equals(all.get(first.rank()-1)) && hits.contains(all.get(e.rank()-1)),"category exact "+e.rank());
                var r=query(bar,"ct"+e.rank());
                check(r.size()==2&&r.get(1).equals(all.get(e.rank()-1)),"category by rank "+e.rank());
                layout(root);
                var group=(ListCell<?>)bar.tree.lookupAll(".list-cell").stream().filter(x->x instanceof ListCell<?> c&&c.getIndex()==0&&!c.isEmpty()).findFirst().orElseThrow();
                check(group.lookupAll(".label").stream().anyMatch(x->e.category().equals(((Label)x).getText())),"category "+e.rank());
            }
            check(renders==9*entries.size()&&rankSearches==4*entries.size(),"incomplete badge checks");
            System.out.println("PASS: "+rankSearches+" rank and badge queries; "+renders+" rendered badges; "+groups.size()+" categories; 4 scope intersections; min margin "+minMargin);
            Files.writeString(report,tsv.toString());
            bar.search.clear();mode.setValue("按出现次数");bar.refresh();
            var listed=rows(bar);
            var expected=Catalog.all().stream().filter(l->CodeTop.forProblem(l.id()).map(it->it.preferred(l.id())).orElse(true))
                    .sorted(Comparator.comparingInt((Lesson l)->CodeTopFrequency.of(l.id()).order()).thenComparing(Lesson::name)).toList();
            check(listed.size()==expected.size()&&listed.subList(0,entries.size()).equals(all),"all question order");
            var extra=new StringBuilder("lesson\tkind\tkey\trank\tfrequency\ttheme\twidth\tbadge_width\tright_margin\tstatus\n");
            int total=0;
            for(int i=entries.size();i<expected.size();i++){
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
            check(total==9*(expected.size()-entries.size()),"incomplete additional badge checks");
            Files.writeString(report.resolveSibling("extra-rank-ui.tsv"),extra.toString());
            System.out.println("PASS: "+(expected.size()-entries.size())+" further lessons, "+total+" badges, including related and unavailable counts");
        }
    }
    public static void main(String[] args)throws Exception{
        Path report=Path.of(args[0]).toAbsolutePath();
        Files.createDirectories(report.getParent());
        var profile=Files.createTempDirectory(report.getParent(),"ct-search-");
        System.setProperty("algostudio.home",profile.toString());
        var t=new FutureTask<>(()->{audit(profile,report);return true;});
        Platform.startup(()->{Platform.setImplicitExit(false);Platform.runLater(t);});
        try{t.get(15,TimeUnit.MINUTES);}finally{Platform.exit();}
    }
}
