package cn.algostudio.desktop;

import javafx.geometry.*;
import javafx.scene.control.*;
import javafx.scene.layout.*;
import static cn.algostudio.desktop.Fx.*;

/** The command belongs to the course strip. Closing tabs never deletes study records. */
final class CourseTabs extends BorderPane {
    // Only the headers live inside this TabPane. Its native overflow menu and
    // scrolling cannot extend under the separate close-all command.
    final TabPane pane=style(new TabPane(){
        @Override protected void layoutChildren(){
            super.layoutChildren();
            for(var button:lookupAll(".tab-close-button")){
                if(!(button instanceof StackPane target)||!target.getChildren().isEmpty())continue;
                var cross=new Region();
                cross.getStyleClass().add("close-cross");
                cross.setMouseTransparent(true);
                cross.setMaxSize(10,10);
                cross.setPrefSize(10,10);
                target.setPickOnBounds(true);
                target.getChildren().add(cross);
            }
        }
    },"documents");
    final Button closeAll,undo;
    private final VBox empty;
    private final HBox strip;
    private boolean presenting;

    CourseTabs(Runnable clear,Runnable restore,Runnable search) {
        setMinSize(0,0);
        pane.setTabClosingPolicy(TabPane.TabClosingPolicy.ALL_TABS);
        pane.setMinWidth(0);
        pane.setMaxWidth(Double.MAX_VALUE);
        HBox.setHgrow(pane,Priority.ALWAYS);
        closeAll=id(action("close-all","全部关闭",clear,"flat","small","close-all"),"close-all-tabs");
        closeAll.setMinWidth(USE_PREF_SIZE);
        closeAll.setMaxHeight(USE_PREF_SIZE);
        closeAll.setAccessibleText("关闭全部课程标签，保留笔记、草稿和进度");
        hint(closeAll,"关闭所有课程标签，保留笔记、草稿和进度。可以撤销。");
        strip=style(row(0,pane,closeAll),"course-strip");
        HBox.setMargin(closeAll,new Insets(0,4,0,4));
        setTop(strip);
        undo=id(action("reset","撤销关闭",restore,"primary"),"restore-tabs");
        hint(undo,"恢复上次关闭的标签和所选课程  Ctrl+Shift+T");
        var find=id(action("search","查找课程",search,"soft"),"find-course");
        var choices=row(10,undo,find);choices.setAlignment(Pos.CENTER);
        var info=para("笔记、草稿和学习进度已保留。","muted");info.setAlignment(Pos.CENTER);
        empty=id(style(new VBox(12,label("已关闭全部课程标签","subtitle"),info,choices),"panel"),"empty-courses");
        empty.setAlignment(Pos.CENTER);
        display(false,0);
    }

    void select(StudyView selected){
        if(getCenter()!=selected)setCenter(selected);
    }

    void present(boolean value) {
        presenting=value;
        show(strip,!value&&!pane.getTabs().isEmpty());
    }

    void display(boolean opened,int undoCount) {
        show(strip,opened&&!presenting);
        if(!opened)setCenter(empty);
        show(undo,!opened&&undoCount>0);
        if(undoCount>0)undo.setText("撤销关闭（"+undoCount+"）");
    }
}
