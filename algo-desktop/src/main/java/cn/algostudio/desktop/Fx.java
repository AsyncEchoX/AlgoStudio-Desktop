package cn.algostudio.desktop;

import javafx.application.Platform;
import javafx.geometry.*;
import javafx.scene.*;
import javafx.scene.control.*;
import javafx.scene.layout.*;
import javafx.scene.shape.*;
import javafx.stage.*;
import javafx.util.Duration;
import javafx.animation.PauseTransition;
import java.util.*;
import java.util.function.*;

/** Small visual primitives shared by all workspaces. */
final class Fx {
    private Fx(){}
    static <T extends Node> T style(T node,String... styles){
        node.getStyleClass().addAll(styles);
        return node;
    }
    static <T extends Node> T id(T node,String id){node.setId(id);return node;}
    static void show(Node n,boolean visible){n.setVisible(visible);n.setManaged(visible);}
    static Region spacer(){Region r=new Region();HBox.setHgrow(r,Priority.ALWAYS);return r;}
    static HBox row(double gap,Node... nodes){
        HBox box=new HBox(gap,nodes);box.setAlignment(Pos.CENTER_LEFT);return box;
    }
    static Label label(String text,String... names){
        Label l=style(new TextCopy.Selectable(text),names); l.setMinWidth(0);return l;
    }
    static Label para(String text,String... styles){
        Label l=label(text,styles);l.setWrapText(true);l.setMaxWidth(Double.MAX_VALUE);l.setMinHeight(Region.USE_PREF_SIZE);
        l.setCursor(Cursor.TEXT);
        return l;
    }
    static Label mono(String text){return label(text,"mono");}
    static Button btn(String text,Runnable r,String... styles){
        Button b=style(new Button(text),styles);
        b.setMinWidth(Region.USE_PREF_SIZE);b.setFocusTraversable(false);b.setOnAction(e->r.run());return b;
    }
    static Button icon(String key,String tip,Runnable r){
        Button b=btn("",r,"icon-button");b.setGraphic(glyph(key));b.setAccessibleText(tip);hint(b,tip);return b;
    }
    static Button action(String key,String text,Runnable r,String... styles){
        Button b=btn(text,r,styles);b.setGraphic(glyph(key));b.setGraphicTextGap(7);return b;
    }
    static MenuItem item(String title,Runnable r){
        MenuItem m=new MenuItem(title);m.setOnAction(e->r.run());return m;
    }
    static MenuButton menu(String key,String tip){
        MenuButton b=style(new MenuButton(null,glyph(key)),"icon-button","no-arrow");
        hint(b,tip);b.setAccessibleText(tip);b.setFocusTraversable(false);return b;
    }
    static void hint(Control c,String s){
        if(c.getTooltip()!=null){c.getTooltip().setText(s);return;}
        Tooltip tp=new Tooltip(s);
        tp.setShowDelay(Duration.millis(300));tp.setMaxWidth(440);tp.setWrapText(true);c.setTooltip(tp);
    }
    static ScrollPane scroll(Node n){
        ScrollPane sp=new ScrollPane(n);
        sp.setFitToWidth(true);sp.setHbarPolicy(ScrollPane.ScrollBarPolicy.NEVER);sp.setMinSize(0,0);return sp;
    }
    static Tab tab(String label,Node node){
        Tab t=new Tab(label,node);t.setClosable(false);return t;
    }
    static <T> ComboBox<T> combo(Collection<T> items,T selected,Consumer<T> listener) {
        ComboBox<T> b=new ComboBox<>(); b.getItems().setAll(items);b.setValue(selected);
        b.setMinWidth(0);b.setFocusTraversable(false);
        b.valueProperty().addListener((o,old,value)->{if(value!=null)listener.accept(value);});return b;
    }
    static PauseTransition debounce(int ms,Runnable r) {
        var delay=new PauseTransition(Duration.millis(ms)); delay.setOnFinished(e->r.run());return delay;
    }
    static List<String> stylesheets(){
        String studio=Fx.class.getResource("/studio.css").toExternalForm();
        var fonts=javafx.scene.text.Font.getFamilies();
        if(fonts.contains("Microsoft YaHei UI")||!fonts.contains("Noto Sans CJK SC"))return List.of(studio);
        String chinese=Fx.class.getResource("/studio-cjk.css").toExternalForm();
        if(!fonts.contains("Noto Sans Mono CJK SC"))return List.of(studio,chinese);
        return List.of(studio,chinese,Fx.class.getResource("/studio-cjk-mono.css").toExternalForm());
    }
    static void dialog(Dialog<?> d,Window owner,String title){
        d.initOwner(owner);d.setTitle("AlgoStudio  ·  "+title);
        DialogPane p=d.getDialogPane();
        TextCopy.install(p);
        p.getStylesheets().addAll(Fx.stylesheets());
        if(owner!=null)for(String name:List.of("light","beige"))
            if(owner.getScene().getRoot().getStyleClass().contains(name))p.getStyleClass().add(name);
        p.getStyleClass().add("studio");
    }
    static boolean confirm(Window w,String title,String text,String action){
        ButtonType ok=new ButtonType(action,ButtonBar.ButtonData.OK_DONE);
        Alert d=new Alert(Alert.AlertType.CONFIRMATION,text,ok,new ButtonType("取消",ButtonBar.ButtonData.CANCEL_CLOSE));
        dialog(d,w,title);d.setHeaderText(title);d.setGraphic(null);d.getDialogPane().setPrefWidth(455);
        return d.showAndWait().orElse(null)==ok;
    }
    static String clean(Throwable e){
        String s=e.getMessage();
        if(e instanceof NumberFormatException)return "请检查整数及其范围，树中的空位置请写 null。";
        if(e instanceof IndexOutOfBoundsException)return "输入范围不符合要求，请按示例检查下标和数据长度。";
        return s==null||s.isBlank()?"操作未完成，请检查输入格式。":s;
    }
    static Region glyph(String name) {
        String data=switch(name) {
            case "logo" -> "M3 16 L9 5 L15 16 M6 12 H17 L21 5 M15 16 L18 20 L22 12";
            case "book" -> "M12 6 Q7 3 2.5 5 V19 Q7 17 12 20 Q17 17 21.5 19 V5 Q17 3 12 6 V20";
            case "code" -> "M8 6 L2 12 L8 18 M16 6 L22 12 L16 18 M14 4 L10 20";
            case "compare" -> "M3 4 H21 V20 H3 Z M12 4 V20 M6 8 H9 M6 12 H9 M15 12 H18 M15 16 H18";
            case "calendar" -> "M3 6 H21 V21 H3 Z M3 10 H21 M7 3 V8 M17 3 V8 M8 15 L11 18 L16 13";
            case "play" -> "M6 3.5 L20 12 L6 20.5 Z";
            case "pause" -> "M6 4 H10 V20 H6 Z M14 4 H18 V20 H14 Z";
            case "prev" -> "M16 5 L9 12 L16 19";
            case "next" -> "M8 5 L15 12 L8 19";
            case "first" -> "M6 4 V20 M18 5 L11 12 L18 19";
            case "last" -> "M18 4 V20 M6 5 L13 12 L6 19";
            case "key" -> "M4 5 L11 12 L4 19 M12 5 L19 12 L12 19";
            case "plus" -> "M5 12 H19 M12 5 V19";
            case "minus" -> "M5 12 H19";
            case "fit" -> "M9 4 H4 V9 M15 4 H20 V9 M4 15 V20 H9 M20 15 V20 H15";
            case "expand" -> "M14 4 H20 V10 M20 4 L13 11 M10 20 H4 V14 M4 20 L11 13";
            case "center" -> "M12 3 V7 M12 17 V21 M3 12 H7 M17 12 H21 M19 12 A7 7 0 1 0 5 12 A7 7 0 1 0 19 12 M13 12 A1 1 0 1 0 11 12 A1 1 0 1 0 13 12";
            case "shuffle" -> "M3 6 H6 Q9 6 12 12 T18 18 H21 M18 15 L21 18 L18 21 M3 18 H6 Q8 18 10 15 M14 9 Q16 6 18 6 H21 M18 3 L21 6 L18 9";
            case "erase" -> "M4 12 L10 5 H21 V19 H10 Z M12 9 L18 15 M18 9 L12 15";
            case "break" -> "M5 5 L13 12 L5 19 Z M18 5 V19";
            case "pin" -> "M6 3 H18 M8 4 V10 L5 13 V15 H19 V13 L16 10 V4 M12 15 V21";
            case "input" -> "M4 6 H20 M4 12 H20 M4 18 H20 M8 3 V9 M16 9 V15 M10 15 V21";
            case "reset" -> "M3 5 V11 H9 M4 10 A8 8 0 1 1 5 17";
            case "close-all" -> "M7 7 H21 V21 H7 Z M3 17 V3 H17 M11 11 L17 17 M17 11 L11 17";
            case "layout" -> "M3 4 H21 V20 H3 Z M9 4 V20";
            case "side" -> "M3 4 H21 V20 H3 Z M15 4 V20";
            case "sun" -> "M12 2 V4 M12 20 V22 M2 12 H4 M20 12 H22 M5 5 L6.5 6.5 M17.5 17.5 L19 19 M5 19 L6.5 17.5 M17.5 6.5 L19 5 M17 12 A5 5 0 1 0 7 12 A5 5 0 1 0 17 12";
            case "moon" -> "M20 15 A9 9 0 1 1 9 3 A9 9 0 0 0 20 15 Z";
            case "star" -> "M12 2 L15 9 L22 9.5 L16.5 14 L18.3 21 L12 17.2 L5.7 21 L7.5 14 L2 9.5 L9 9 Z";
            case "search" -> "M17 10 A7 7 0 1 0 3 10 A7 7 0 1 0 17 10 M15 15 L21 21";
            case "link" -> "M10 6 H4 V20 H18 V14 M14 4 H20 V10 M20 4 L10 14";
            case "note" -> "M16 4 H4 V20 H20 V12 M9 15 L10 11 L18 3 L21 6 L13 14 Z";
            case "graph" -> "M9 6 A3 3 0 1 0 3 6 A3 3 0 1 0 9 6 M9 18 A3 3 0 1 0 3 18 A3 3 0 1 0 9 18 M21 12 A3 3 0 1 0 15 12 A3 3 0 1 0 21 12 M9 7 L15 11 M9 17 L15 13 M6 9 V15";
            case "chart" -> "M4 20 H21 M6 16 V10 M12 16 V4 M18 16 V7";
            case "clock" -> "M21 12 A9 9 0 1 0 3 12 A9 9 0 1 0 21 12 M12 7 V12 L16 14";
            case "check" -> "M4 12 L10 18 L21 6";
            case "folder" -> "M3 6 H10 L12 9 H21 V19 H3 Z M3 11 H21";
            case "save" -> "M4 3 H17 L21 7 V21 H4 Z M8 3 V10 H16 V3 M8 21 V14 H16 V21";
            case "stop" -> "M5 5 H19 V19 H5 Z";
            case "down" -> "M5 8 L12 15 L19 8";
            default -> "M4 12 H5 M11.5 12 H12.5 M19 12 H20";
        };
        SVGPath path=new SVGPath();path.setContent(data);path.setStrokeLineCap(StrokeLineCap.ROUND);
        path.setStrokeLineJoin(StrokeLineJoin.ROUND);
        path.getStyleClass().addAll("glyph","g-"+name);
        path.setScaleX(.79);path.setScaleY(.79);
        StackPane holder=style(new StackPane(path),"glyph-box");
        holder.setMinSize(18,18);holder.setPrefSize(18,18);holder.setMaxSize(18,18);
        holder.setMouseTransparent(true);return holder;
    }
}
