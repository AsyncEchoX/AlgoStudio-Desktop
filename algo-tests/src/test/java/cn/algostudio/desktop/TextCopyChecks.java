package cn.algostudio.desktop;

import javafx.event.EventType;
import javafx.scene.Scene;
import javafx.scene.input.*;
import javafx.scene.layout.VBox;
import javafx.scene.shape.Path;
import javafx.scene.text.Text;
import java.util.ArrayList;
import static org.junit.jupiter.api.Assertions.*;

/** Exercise native JavaFX layout and menus without changing the user's clipboard. */
final class TextCopyChecks {
    private TextCopyChecks() {}
    static void selectPrefix(TextCopy.Selectable label,int length) {
        var glyphs=(Text)label.lookup(".text");
        var bounds=glyphs.localToScene(glyphs.getBoundsInLocal());
        double y=bounds.getMinY()+6, left=bounds.getMinX(), x=left;
        while (x<bounds.getMaxX() && label.index(x,y)<length) x+=.5;
        assertEquals(length,label.index(x,y));
        mouse(label,MouseEvent.MOUSE_PRESSED,left,y);
        mouse(label,MouseEvent.MOUSE_DRAGGED,x,y);
        mouse(label,MouseEvent.MOUSE_RELEASED,x,y);
        assertEquals(label.getText().substring(0,length),label.selected());
    }
    static void verify() {
        var label=(TextCopy.Selectable)Fx.para("二分查找 → Python 🐍\n缩小区间，保留候选位置。","prose");
        var root=new VBox(label);
        root.getStyleClass().add("studio");
        var scene=new Scene(root,184,180);
        scene.getStylesheets().add(Fx.class.getResource("/studio.css").toExternalForm());
        var copied=new ArrayList<String>();
        TextCopy ctrl=new TextCopy(root,copied::add);
        root.applyCss();root.layout();
        var glyphs=(Text)label.lookup(".text");
        assertNotNull(glyphs);
        double y=glyphs.localToScene(glyphs.getBoundsInLocal()).getMinY()+5;
        double left=glyphs.localToScene(glyphs.getBoundsInLocal()).getMinX();
        double x=left;
        while (x<180 && label.index(x,y)<4) x+=.2;
        assertEquals(4,label.index(x,y));
        mouse(label,MouseEvent.MOUSE_PRESSED,left,y);
        mouse(label,MouseEvent.MOUSE_DRAGGED,x,y);
        mouse(label,MouseEvent.MOUSE_RELEASED,x,y);
        assertEquals("二分查找",label.selected());
        root.layout();
        assertTrue(label.getChildrenUnmodifiable().stream().anyMatch(n ->
                n instanceof Path p && p.getBoundsInParent().getWidth()>12 && !p.isManaged() && p.isMouseTransparent()));
        var menu=ctrl.menu(label);
        menu.getItems().getFirst().fire();
        assertEquals("二分查找",copied.getLast());
        mouse(label,MouseEvent.MOUSE_PRESSED,x,y);
        mouse(label,MouseEvent.MOUSE_DRAGGED,left,y);
        mouse(label,MouseEvent.MOUSE_RELEASED,left,y);
        root.fireEvent(new KeyEvent(KeyEvent.KEY_PRESSED,"","",KeyCode.C,false,true,false,false));
        assertEquals(2,copied.size());
        assertEquals("二分查找",copied.getLast());
        menu.getItems().getLast().fire();
        String original=label.getText();
        assertEquals(original,label.selected());
        label.setText("下一步");
        assertEquals("",label.selected());
        menu.getItems().get(1).fire();
        assertEquals(original,copied.getLast());
        ctrl.menu(label).getItems().getFirst().fire();
        assertEquals("下一步",copied.getLast());
        assertTrue(label.getChildrenUnmodifiable().stream().noneMatch(n -> n instanceof Path));
        var cell=new javafx.scene.control.ListCell<String>();
        cell.setText("search() 第 6 行");
        var stackMenu=ctrl.menu(cell);
        cell.setText("下一帧");
        stackMenu.getItems().getFirst().fire();
        assertEquals("search() 第 6 行",copied.getLast());
    }
    private static void mouse(TextCopy.Selectable label,EventType<MouseEvent> type,double x,double y) {
        label.fireEvent(new MouseEvent(type,x,y,x,y,MouseButton.PRIMARY,1,false,false,false,false,
                type!=MouseEvent.MOUSE_RELEASED,false,false,false,false,false,new PickResult(label,x,y)));
    }
}
