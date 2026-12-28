package cn.algostudio.desktop;

import cn.algostudio.debugger.JavaEditor;
import javafx.beans.InvalidationListener;
import javafx.event.EventTarget;
import javafx.geometry.Point2D;
import javafx.scene.*;
import javafx.scene.control.*;
import javafx.scene.input.*;
import javafx.scene.paint.Color;
import javafx.scene.shape.Path;
import javafx.scene.text.Text;

import java.util.function.Consumer;

/** One selection per window. Labels remain lightweight and keep their original wrapping. */
final class TextCopy {
    static final class Selectable extends Label {
        private Path highlight;
        private int start, end;

        Selectable(String value) { super(value); }
        private Text glyphs() {
            for (Node child : getChildren()) if (child instanceof Text t) return t;
            return null;
        }
        int index(double sceneX, double sceneY) {
            var t = glyphs();
            if (t == null) return 0;
            Point2D local = t.sceneToLocal(sceneX, sceneY);
            int i = t.hitTest(local).getInsertionIndex();
            i = Math.clamp(i, 0, getText().length());
            if (i > 0 && i < getText().length() && Character.isLowSurrogate(getText().charAt(i))) i++;
            return i;
        }
        void select(int anchor, int caret) {
            start = Math.min(anchor, caret);
            end = Math.max(anchor, caret);
            if (end == start) {
                if (highlight != null) getChildren().remove(highlight);
                return;
            }
            if (highlight == null) {
                highlight = new Path();
                highlight.setManaged(false);
                highlight.setMouseTransparent(true);
                highlight.setStroke(null);
                highlight.setFill(Color.rgb(56, 148, 244, .38));
            }
            redraw();
        }
        private void redraw() {
            if (start == end) return;
            var t = glyphs();
            if (t == null) return;
            int max = t.getText().length();
            if (!getChildren().contains(highlight)) getChildren().add(0, highlight);
            highlight.setLayoutX(t.getLayoutX());
            highlight.setLayoutY(t.getLayoutY());
            highlight.getElements().setAll(t.rangeShape(Math.min(start,max), Math.min(end,max)));
        }
        @Override protected void layoutChildren() {
            super.layoutChildren();
            redraw();
        }
        String selected() { return getText().substring(start,end); }
    }

    private final Consumer<String> copy;
    private Selectable owner;
    private int anchor;
    private boolean dragging;
    private final InvalidationListener invalidate = property -> clear();

    static void install(Parent root) {
        new TextCopy(root, value -> {
            var content = new ClipboardContent();
            content.putString(value);
            Clipboard.getSystemClipboard().setContent(content);
        });
    }
    TextCopy(Parent root, Consumer<String> copy) {
        this.copy = copy;
        root.addEventFilter(MouseEvent.MOUSE_PRESSED, e -> {
            if (e.getButton()!=MouseButton.PRIMARY) return;
            clear();
            if (!(label(e.getTarget()) instanceof Selectable s) || s.getOnMouseClicked()!=null) return;
            activate(s);
            if (e.getClickCount()>=2) {
                s.select(0,s.getText().length());
            } else {
                anchor = s.index(e.getSceneX(),e.getSceneY());
                dragging = true;
            }
        });
        root.addEventFilter(MouseEvent.MOUSE_DRAGGED, e -> {
            if (owner==null || !dragging || !e.isPrimaryButtonDown()) return;
            owner.select(anchor, owner.index(e.getSceneX(), e.getSceneY()));
            e.consume();
        });
        root.addEventFilter(MouseEvent.MOUSE_RELEASED, e -> dragging=false);
        root.addEventFilter(KeyEvent.KEY_PRESSED, e -> {
            if (owner==null) return;
            if (e.getCode()==KeyCode.ESCAPE) { clear(); return; }
            if (!e.isShortcutDown() || e.isAltDown()) return;
            if (e.getCode()==KeyCode.A) {
                owner.select(0,owner.getText().length());
                e.consume();
            } else if (e.getCode()==KeyCode.C && !owner.selected().isEmpty()) {
                copy.accept(owner.selected());
                e.consume();
            }
        });
        root.addEventFilter(ContextMenuEvent.CONTEXT_MENU_REQUESTED, e -> {
            Labeled target = label(e.getTarget());
            if (target == null || target.getContextMenu()!=null) return;
            ContextMenu menu = menu(target);
            menu.show(target,e.getScreenX(),e.getScreenY());
            e.consume();
        });
    }
    private static Labeled label(EventTarget target) {
        Labeled found = null;
        for (Node n = target instanceof Node node ? node : null; n!=null; n=n.getParent()) {
            if (n instanceof TextInputControl || n instanceof JavaEditor || n instanceof ButtonBase
                    || n instanceof ComboBoxBase<?>) return null;
            // A debugger stack entry can be a text-only ListCell without a Label.
            if (found==null && n instanceof Labeled l && (l instanceof Label || l instanceof Cell<?>)
                    && l.getText()!=null && !l.getText().isBlank()) found=l;
        }
        return found;
    }
    private void activate(Selectable s) {
        if (owner==s) return;
        clear();
        owner=s;
        s.textProperty().addListener(invalidate);
        s.sceneProperty().addListener(invalidate);
    }
    private void clear() {
        dragging=false;
        if (owner==null) return;
        owner.textProperty().removeListener(invalidate);
        owner.sceneProperty().removeListener(invalidate);
        owner.select(0,0);
        owner=null;
    }
    ContextMenu menu(Labeled target) {
        // Snapshot before opening the menu. During playback the live label can change.
        String all=target.getText();
        String selected=owner==target ? owner.selected() : "";
        var menu=new ContextMenu();
        if (!selected.isEmpty()) menu.getItems().add(Fx.item("复制选中文字", () -> copy.accept(selected)));
        menu.getItems().add(Fx.item("复制全部文字", () -> copy.accept(all)));
        if (target instanceof Selectable s) menu.getItems().add(Fx.item("全选", () -> {
            if (s.getScene()!=null && all.equals(s.getText())) {
                activate(s);
                s.select(0,all.length());
            }
        }));
        return menu;
    }
}
