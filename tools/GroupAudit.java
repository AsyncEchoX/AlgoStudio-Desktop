package cn.algostudio.desktop;
import cn.algostudio.storage.Store;
import cn.algostudio.library.CodeTop;
import javafx.application.*;
import javafx.scene.*;
import javafx.scene.control.*;
import javafx.scene.input.*;
import javafx.scene.layout.*;
import javafx.scene.image.*;
import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
/** Check complete category rows on virtualised lists with three sizes and palettes.
 * All events target a private test Scene. No native mouse or keyboard input is used.
 */
public final class GroupAudit {
    static final AtomicInteger selected=new AtomicInteger();
    static Sidebar bar;
    static StackPane root;
    static int events;
    static String spot;
    static void check(boolean ok,String msg){if(!ok)throw new AssertionError(spot+" "+msg);}
    static void layout(){root.applyCss();root.layout();root.applyCss();root.layout();}
    static ListCell<?> find(int index,boolean allowScroll){
        layout();
        for(int t=0;t<2;t++){
            for(var n:bar.tree.lookupAll(".list-cell")){
                if(n instanceof ListCell<?> cell && cell.isVisible()&&!cell.isEmpty()&&cell.getIndex()==index){
                    double y=bar.tree.sceneToLocal(cell.localToScene(cell.getBoundsInLocal())).getCenterY();
                    double half=bar.tree.getFixedCellSize()/2;
                    if(y>=half-.5 && y<=bar.tree.getHeight()-half+.5)return cell;
                }
            }
            if(!allowScroll)break;
            bar.tree.scrollTo(index);layout();
        }
        throw new AssertionError(spot+" could not see "+index+" in "+bar.tree.getItems().size()+" scroll allowed "+allowScroll);
    }
    static void click(int index,int part,int count){
        var cell=find(index,false);
        var node=part<0?cell:((HBox)cell.getGraphic()).getChildren().get(part);
        var b=node.localToScene(node.getBoundsInLocal());
        double x=part<0?b.getMaxX()-3:b.getCenterX(),y=b.getCenterY();
        check(cell.contains(cell.sceneToLocal(x,y)),"target outside row, part "+part);
        for(var type:List.of(MouseEvent.MOUSE_PRESSED,MouseEvent.MOUSE_RELEASED,MouseEvent.MOUSE_CLICKED)){
            node.fireEvent(new MouseEvent(type,x,y,x,y,MouseButton.PRIMARY,count,false,false,false,false,
                    type==MouseEvent.MOUSE_PRESSED,false,false,false,false,true,new PickResult(node,x,y)));
        }
        events++;
        layout();
        check(selected.get()==0,"activated a lesson");
    }
    static void capture(Path f)throws Exception{
        layout();
        var image=bar.snapshot(null,null);
        int w=(int)image.getWidth(),h=(int)image.getHeight();
        var out=new BufferedImage(w,h,BufferedImage.TYPE_INT_ARGB);
        int[] rgb=new int[w*h];
        image.getPixelReader().getPixels(0,0,w,h,PixelFormat.getIntArgbInstance(),rgb,0,w);
        out.setRGB(0,0,w,h,rgb,0,w);
        ImageIO.write(out,"png",f.toFile());
    }
    @SuppressWarnings("unchecked")
    static void trial(Path target)throws Exception{
        var dir=target.getParent();
        try(var store=new Store(dir.resolve("group-fixture.db"));var out=Files.newBufferedWriter(target)){
            bar=new Sidebar(store,l->selected.incrementAndGet(),()->{});
            root=new StackPane(bar);root.getStyleClass().add("studio");
            var scene=new Scene(root,235,660);
            scene.getStylesheets().add(GroupAudit.class.getResource("/studio.css").toExternalForm());
            var mode=(ComboBox<String>)bar.lookup("#course-mode");
            out.write("theme\twidth\tmode\tquery\tgroups\tevents\tstatus\n");
            for(var theme:List.of("黑色","白色","米色")){
                root.getStyleClass().removeAll("light","beige");
                if(!theme.equals("黑色"))root.getStyleClass().add("light");
                if(theme.equals("米色"))root.getStyleClass().add("beige");
                for(int w:new int[]{235,165,340}){
                    root.resize(w,660);layout();
                    for(int kind=0;kind<3;kind++){
                        String name=kind==0?"算法分类":"按最优解分类";
                        mode.setValue(name);bar.search.setText(kind==2?"ct":"");bar.refresh();
                        bar.active("binary");layout();
                        int initial=events;
                        var rows=List.copyOf((List<?>)bar.tree.getItems());
                        int groups=0;
                        for(int i=0;i<rows.size();i++){
                            spot=theme+" "+w+" "+name+" "+kind+" #"+i;
                            var c=find(i,true);
                            if(!c.getPseudoClassStates().contains(javafx.css.PseudoClass.getPseudoClass("group")))continue;
                            String description=c.getAccessibleText();
                            check(description!=null,"missing help");
                            boolean open=description.endsWith("已展开");
                            int children=Integer.parseInt(((Label)((HBox)c.getGraphic()).getChildren().get(2)).getText());
                            check(children>0,"missing children");
                            for(int k:new int[]{0,1,2,-1}){
                                click(i,k,1);
                                check(bar.tree.getItems().size()==rows.size()+(open?-children:children),"click "+k);
                                check(find(i,false).getAccessibleText().endsWith(open?"已收起":"已展开"),"icon");
                                click(i,k,2);
                                check(bar.tree.getItems().equals(rows),"did not restore rows");
                                check(find(i,false).getAccessibleText().equals(description),"did not restore header");
                            }
                            groups++;
                        }
                        check(groups==(kind==0?17:CodeTop.all().stream().map(CodeTop.Entry::category).distinct().count()),"groups "+groups);
                        String line=theme+"\t"+w+"\t"+name+"\t"+bar.search.getText()+"\t"+groups+"\t"+(events-initial)+"\tPASS";
                        System.out.println(line);out.write(line+"\n");out.flush();
                    }
                    bar.search.clear();mode.setValue("算法分类");bar.refresh();
                    spot=theme+" "+w+" scrolled-fold";
                    int start=bar.tree.getItems().size()-1;
                    find(start,true);click(start,1,1);
                    bar.tree.scrollTo(bar.tree.getItems().size()-1);layout();
                    var collapse=(Button)bar.lookup("#fold-current-group");
                    check(collapse.isVisible()&&"收起 数学".equals(collapse.getAccessibleText()),"offscreen");
                    var bounds=collapse.localToScene(collapse.getBoundsInLocal());
                    check(bounds.getMinX()>=0 && bounds.getMaxX()<=w+1 && bounds.getWidth()>=18,"fold bounds "+bounds);
                    collapse.fire();layout();
                    check(!collapse.isVisible()&&find(start,false).getAccessibleText().endsWith("已收起"),"hidden after closing");
                    check(selected.get()==0,"changed active lesson");
                    System.out.println(spot+" PASS");
                }
            }
            check(events==9*(1+8*(17+2*CodeTop.all().stream().map(CodeTop.Entry::category).distinct().count())),"click count "+events);
            bar.search.clear();mode.setValue("算法分类");bar.refresh();
            root.getStyleClass().removeAll("light","beige");root.resize(304,586);layout();
            int math=bar.tree.getItems().size()-1;
            spot="数学 after scrolling to the final child";
            var c=find(math,true);
            check(c.getAccessibleText().startsWith("数学，"),"last group");
            click(math,1,1);
            bar.tree.scrollTo(bar.tree.getItems().size()-1);layout();
            capture(dir.resolve("math-open.png"));
            var fold=(Button)bar.lookup("#fold-current-group");
            check(fold.isVisible() && fold.getAccessibleText().equals("收起 数学"),"fold off-screen header");
            fold.fire();layout();
            check(selected.get()==0,"fold must not open a lesson");
            check(find(math,false).getAccessibleText().endsWith("已收起"),"heading after collapse");
            capture(dir.resolve("math-closed.png"));
            click(math,0,1);
            capture(dir.resolve("math-repeat.png"));
            find(math,true);
            click(math,1,2);
            check(find(math,false).getAccessibleText().endsWith("已收起"),"second regular click");
            System.out.println("Math title: "+find(math,false).getAccessibleText());
            System.out.println("Completed "+events+" presses with no accidental lesson switches");
        }
    }
    public static void main(String[] args)throws Exception{
        var r=new CompletableFuture<Boolean>();
        Platform.startup(()->{
            Platform.setImplicitExit(false);
            Thread.currentThread().setUncaughtExceptionHandler((t,e)->r.completeExceptionally(e));
            Platform.runLater(()->{
                try{trial(Path.of(args[0]));r.complete(true);}
                catch(Throwable ex){r.completeExceptionally(ex);}
            });
        });
        try{r.get(24,TimeUnit.MINUTES);}finally{Platform.exit();}
    }
}
