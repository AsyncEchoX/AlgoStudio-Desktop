package cn.algostudio.debugger;

import javafx.geometry.Pos;
import javafx.scene.control.*;
import javafx.scene.input.Clipboard;
import javafx.scene.input.ClipboardContent;
import javafx.scene.layout.BorderPane;
import javafx.scene.layout.HBox;

import java.util.ArrayList;
import java.util.List;

/** Bound the number of TextArea paragraphs even if the whole 64 KiB stream consists of newlines. */
final class OutputPane extends BorderPane {
    private static final int PAGE_LINES = 400;
    private static final int PAGE_CHARS = 16 * 1024;
    private final TextArea text = new TextArea();
    private final Button previous = new Button("‹");
    private final Button next = new Button("›");
    private final ComboBox<Integer> page = new ComboBox<>();
    private final Label total = new Label();
    private final Button copy = new Button("复制全部");
    private final HBox controls = new HBox(4, previous, page, total, next, copy);
    private final List<Integer> starts = new ArrayList<>();
    private String content = "";
    private boolean assigning;

    OutputPane(String prompt) {
        setMinSize(0,0);
        getStyleClass().add("jdi-output");
        text.setEditable(false);
        text.setPromptText(prompt);
        text.setWrapText(true);
        text.setPrefRowCount(4);
        text.setMinSize(0,0);
        setCenter(text);
        controls.setAlignment(Pos.CENTER_LEFT);
        controls.getStyleClass().add("jdi-pages");
        previous.setTooltip(new Tooltip("上一页"));
        next.setTooltip(new Tooltip("下一页"));
        page.setTooltip(new Tooltip("跳到指定输出页"));
        page.setPrefWidth(72);
        copy.setTooltip(new Tooltip("复制所有页已捕获的输出"));
        page.setOnAction(e -> {
            if (!assigning && page.getValue() != null) render(page.getValue() - 1, false);
        });
        previous.setOnAction(e -> page.getSelectionModel().selectPrevious());
        next.setOnAction(e -> page.getSelectionModel().selectNext());
        copy.setOnAction(e -> {
            var clipboard = new ClipboardContent();
            clipboard.putString(content);
            Clipboard.getSystemClipboard().setContent(clipboard);
        });
    }

    String getText() { return content; }
    void setTextStyle(String style) { text.setStyle(style); }
    void clear() { show("", false); }
    void show(String value, boolean follow) {
        if (value.equals(content) && follow) return;
        content = value;
        starts.clear();
        starts.add(0);
        int lines = 0;
        for (int i = 0; i < value.length() - 1; i++) {
            char c = value.charAt(i);
            if (c == '\n') lines++;
            if ((lines >= PAGE_LINES || i + 1 - starts.getLast() >= PAGE_CHARS)
                    && !Character.isHighSurrogate(c)) {
                starts.add(i + 1);
                lines = 0;
            }
        }
        int target = follow ? starts.size() - 1 : 0;
        assigning = true;
        try {
            boolean paged = starts.size() > 1;
            setTop(paged ? controls : null);
            if (paged) {
                page.getItems().clear();
                for (int i = 1; i <= starts.size(); i++) page.getItems().add(i);
                total.setText("/ " + starts.size());
                page.getSelectionModel().select(target);
            }
        } finally { assigning = false; }
        render(target, follow);
    }

    private void render(int index, boolean follow) {
        if (index < 0 || index >= starts.size()) return;
        int end = index + 1 < starts.size() ? starts.get(index + 1) : content.length();
        var part = content.substring(starts.get(index), end);
        text.setWrapText(part.length() <= 4096);
        if (!part.equals(text.getText())) text.setText(part);
        text.positionCaret(follow ? text.getLength() : 0);
        text.setScrollTop(follow ? Double.MAX_VALUE : 0);
        previous.setDisable(index == 0);
        next.setDisable(index == starts.size() - 1);
    }
}
