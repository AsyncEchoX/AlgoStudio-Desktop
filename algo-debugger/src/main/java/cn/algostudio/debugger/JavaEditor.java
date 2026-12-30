package cn.algostudio.debugger;

import cn.algostudio.core.Language;
import javafx.animation.AnimationTimer;
import javafx.animation.PauseTransition;
import javafx.application.Platform;
import javafx.beans.InvalidationListener;
import javafx.beans.binding.Bindings;
import javafx.css.PseudoClass;
import javafx.geometry.Bounds;
import javafx.geometry.Insets;
import javafx.geometry.Pos;
import javafx.scene.Cursor;
import javafx.scene.Node;
import javafx.scene.control.*;
import javafx.scene.input.Clipboard;
import javafx.scene.input.ClipboardContent;
import javafx.scene.input.KeyCode;
import javafx.scene.input.KeyEvent;
import javafx.scene.input.MouseButton;
import javafx.scene.input.MouseEvent;
import javafx.scene.input.ScrollEvent;
import javafx.scene.layout.BorderPane;
import javafx.scene.layout.Background;
import javafx.scene.layout.BackgroundFill;
import javafx.scene.layout.HBox;
import javafx.scene.layout.Region;
import javafx.scene.shape.Rectangle;
import javafx.scene.text.Font;
import javafx.util.Duration;
import org.fxmisc.flowless.VirtualizedScrollPane;
import org.fxmisc.richtext.CodeArea;

import java.util.*;
import java.util.function.BooleanSupplier;
import java.util.function.Consumer;
import java.util.function.IntConsumer;

/** The same editor is used in the laboratory, lesson player and writing exercises. All public line numbers are 1-based. */
public final class JavaEditor extends BorderPane {
    private final FollowArea area = new FollowArea();
    private final Consumer<String> copy;
    private final Set<Integer> stops = new TreeSet<>();
    private Consumer<String> onChange = ignored -> {};
    private Runnable onEdit = () -> {};
    private BooleanSupplier allowReplace = () -> true;
    private Consumer<Set<Integer>> onStops = ignored -> {};
    private IntConsumer onLine = ignored -> {};
    private IntConsumer lessonLine;
    private boolean sqlListing;
    private final TextField query = new TextField();
    private final Label matches = new Label();
    private final PauseTransition delay = new PauseTransition(Duration.millis(60));
    private JavaTokens tokens = new JavaTokens("");
    private int active, errorLine, left = -1, right = -1, fontPixels = 14;
    private Language language = Language.JAVA;
    private boolean replacing, dirty, following;
    private boolean reduced, revealQueued;
    private static final PseudoClass EXECUTING = PseudoClass.getPseudoClass("executing");
    private static final Object ROW_OWNER = new Object();
    private final FollowLine follow = new FollowLine();
    private final Region framePalette = new Region();
    private final FrameInsets insets = new FrameInsets();
    private final ExecutionSlide slide = new ExecutionSlide(area, framePalette, insets::update);
    private String previous = "";
    private static final String FAMILY = Font.getFamilies().contains("JetBrains Mono") ? "JetBrains Mono" : "Consolas";

    public JavaEditor() {
        this(text -> {
            var content = new ClipboardContent();
            content.putString(text);
            Clipboard.getSystemClipboard().setContent(content);
        });
    }

    JavaEditor(Consumer<String> copy) {
        this.copy = Objects.requireNonNull(copy);
        setMinSize(0, 0);
        getStyleClass().add("java-view");
        getStylesheets().add(Objects.requireNonNull(JavaEditor.class.getResource("editor.css")).toExternalForm());
        // One zero-sized CSS swatch per editor keeps the theme out of the scroll path.
        framePalette.getStyleClass().add("j-frame-palette");
        framePalette.setManaged(false);
        framePalette.setMouseTransparent(true);
        getChildren().add(framePalette);
        area.installFrame(slide.node());
        framePalette.backgroundProperty().addListener((obs, old, next) -> insets.update());
        area.setWrapText(false);
        area.setUseInitialStyleForInsertion(true);
        configureLanguage();
        area.setContextMenu(copyMenu());
        area.setParagraphGraphicFactory(this::gutter);
        area.heightProperty().addListener((obs, old, next) -> requestReveal());
        area.widthProperty().addListener((obs, old, next) -> {
            insets.update();
            if (area.isWrapText()) requestReveal();
        });
        area.setMinSize(0, 0);
        var scroll = new VirtualizedScrollPane<>(area);
        scroll.setMinSize(0, 0);
        scroll.addEventFilter(ScrollEvent.SCROLL, e -> cancelReveal());
        scroll.addEventFilter(MouseEvent.MOUSE_PRESSED, e -> cancelReveal());
        sceneProperty().addListener((obs, old, next) -> {
            if (next == null) cancelReveal();
            else requestReveal();
        });
        setCenter(scroll);
        setFontSize(14);
        delay.setOnFinished(e -> recolour());
        area.textProperty().addListener((obs, old, text) -> {
            if (replacing) return;
            slide.finish();
            adjustStops(old, text);
            previous = text;
            dirty = true;
            delay.playFromStart();
            onEdit.run();
            onChange.accept(text);
        });
        area.caretPositionProperty().addListener((obs, old, pos) -> {
            if (!dirty && !replacing && !following && area.getLength() == previous.length()) Platform.runLater(this::matchBrackets);
        });
        area.addEventFilter(KeyEvent.KEY_PRESSED, this::key);
        area.addEventHandler(MouseEvent.MOUSE_CLICKED, e -> {
            if (e.getButton() == MouseButton.PRIMARY) onLine.accept(area.getCurrentParagraph() + 1);
        });
        query.setOnAction(e -> search(false));
        query.setPrefColumnCount(11);
        query.setMinWidth(62);
        query.setOnKeyPressed(e -> {
            if (e.getCode() == KeyCode.ESCAPE) hideFind();
        });
    }

    public void setCode(String source) {
        if (!allowReplace.getAsBoolean()) return;
        String text = Objects.requireNonNullElse(source, "").replace("\r\n", "\n").replace('\r', '\n');
        if (text.equals(area.getText())) return;
        replacing = true;
        try {
            delay.stop();
            cancelReveal();
            errorLine = active = 0;
            stops.clear();
            area.replaceText(text);
            area.getUndoManager().forgetHistory();
            area.moveTo(0);
            area.scrollXToPixel(0);
            area.scrollYToPixel(0);
            previous = text;
            recolour();
            area.setParagraphGraphicFactory(this::gutter);
        } finally {
            replacing = false;
        }
        onEdit.run();
        onChange.accept(text);
    }

    public String getCode() { return area.getText(); }
    /** A read-only teaching listing. Its gutter navigates explanations instead of setting breakpoints. */
    public void showLesson(String source, boolean sql, IntConsumer jump) {
        lessonLine = Objects.requireNonNull(jump);
        sqlListing = sql;
        setEditable(false);
        setLanguage(Language.JAVA);
        configureLanguage();
        if (Objects.equals(source, getCode())) {
            recolour();
            area.setParagraphGraphicFactory(this::gutter);
        } else setCode(source);
    }
    /** SQL has its own practice editor. Neither its gutter nor Ctrl+F8 creates debugger stops. */
    public void openSqlDraft(String source) {
        lessonLine=null;
        sqlListing=true;
        setEditable(true);
        setLanguage(Language.JAVA);
        configureLanguage();
        setCode(source);
        // Switching between two empty drafts must not carry the previous task's undo stack.
        area.getUndoManager().forgetHistory();
        area.setParagraphGraphicFactory(this::gutter);
        hideFind();
    }
    public void focusCode() { area.requestFocus(); }
    public void insertIdentifier(String name) {
        if(!sqlListing||!area.isEditable())return;
        area.replaceSelection(name);
        area.requestFocus();
        area.requestFollowCaret();
    }
    public void setCpp(boolean enabled) { setLanguage(Language.of(enabled)); }
    public boolean isCpp() { return language == Language.CPP; }
    public Language language() { return language; }
    public void setLanguage(Language next) {
        if (language == next) return;
        cancelReveal();
        language = Objects.requireNonNull(next);
        configureLanguage();
        delay.stop();
        recolour();
        requestReveal();
    }
    private void configureLanguage() {
        String name=sqlListing?"SQL":language.label();
        String action=lessonLine!=null?"点击行号定位讲解":sqlListing?"Ctrl 加回车运行判题":"点击行号设置断点";
        area.setAccessibleText(name + " 代码，拖选后右键复制，"+action+"，Ctrl 加 F 查找");
        query.setPromptText("查找 " + name + " 代码");
    }
    /** Reduced motion keeps immediate line alignment without sliding the frame or scrolling gradually. */
    public void setReduced(boolean value) {
        reduced = value;
        if (value) { slide.finish(); follow.stop(); }
    }
    public void setWrapText(boolean wrap) {
        if (area.isWrapText() == wrap) return;
        slide.finish();
        area.setWrapText(wrap);
        requestReveal();
    }
    public void setEditable(boolean enabled) { area.setEditable(enabled); }
    public boolean isEditable() { return area.isEditable(); }
    public int currentLine() { return area.getCurrentParagraph() + 1; }
    public int currentColumn() { return area.getCaretColumn() + 1; }
    public int highlightedLine() { return active; }
    public Set<Integer> breakpoints() { return Set.copyOf(stops); }
    public void setBreakpoints(Set<Integer> lines) {
        stops.clear();
        for (int line : lines) if (valid(line)) stops.add(line);
        area.setParagraphGraphicFactory(this::gutter);
        onStops.accept(breakpoints());
    }
    public void setLight(boolean light) {
        getStyleClass().remove("editor-day");
        if (light) getStyleClass().add("editor-day");
    }
    public void setFontSize(int pixels) {
        if (pixels != fontPixels) slide.finish();
        fontPixels = Math.clamp(pixels, 10, 36);
        area.setStyle("-fx-font-family: '" + FAMILY + "'; -fx-font-size: " + fontPixels + "px;");
        requestReveal();
    }
    public void onChange(Consumer<String> listener) { onChange = Objects.requireNonNull(listener); }
    void onEdit(Runnable listener) { onEdit = Objects.requireNonNull(listener); }
    void allowReplaceWhen(BooleanSupplier allowed) { allowReplace = Objects.requireNonNull(allowed); }
    public void onBreakpoints(Consumer<Set<Integer>> listener) { onStops = Objects.requireNonNull(listener); }
    public void onLine(IntConsumer listener) { onLine = Objects.requireNonNull(listener); }

    public void highlight(int line) { highlight(line, 1050); }
    public void highlight(int line, double stepMillis) { mark(line, 0, stepMillis); }
    /** Hand off only the visual position when showing the same step in another listing. */
    public Optional<Bounds> highlightBounds() {
        return active == 0 || reduced ? Optional.empty() : Optional.ofNullable(slide.current(active));
    }
    public void slideFrom(Bounds previous, double stepMillis) {
        if (!reduced && valid(active)) {
            slide.inherit(previous, active, stepMillis);
            insets.update();
        }
    }
    public void error(int line, int column) {
        mark(0, line, 0);
        if (valid(line)) {
            int pos = Math.clamp(column - 1, 0, area.getParagraphLength(line - 1));
            area.moveTo(line - 1, pos);
            area.requestFollowCaret();
        }
    }
    public void find() {
        String selected = area.getSelectedText();
        if (!selected.isBlank() && !selected.contains("\n")) query.setText(selected);
        if (getTop() == null) {
            Button back = button("↑", () -> search(true), "上一个匹配");
            Button next = button("↓", () -> search(false), "下一个匹配");
            Button close = button("×", this::hideFind, "关闭查找");
            HBox row = new HBox(4, query, matches, back, next, close);
            row.getStyleClass().add("java-find");
            row.setAlignment(Pos.CENTER_LEFT);
            setTop(row);
        }
        query.requestFocus();
        query.selectAll();
    }
    private static Button button(String text, Runnable action, String hint) {
        Button b = new Button(text);
        b.setOnAction(e -> action.run());
        b.setTooltip(new Tooltip(hint));
        b.setAccessibleText(hint);
        return b;
    }
    private void hideFind() { setTop(null); area.requestFocus(); }
    private void search(boolean backward) {
        String s = getCode(), word = query.getText();
        if (word.isEmpty()) return;
        int pos = backward ? s.lastIndexOf(word, area.getSelection().getStart() - 1)
                           : s.indexOf(word, area.getSelection().getEnd());
        if (pos < 0) pos = backward ? s.lastIndexOf(word) : s.indexOf(word);
        if (pos < 0) { matches.setText("无匹配"); return; }
        area.selectRange(pos, pos + word.length());
        area.requestFollowCaret();
        matches.setText("行 " + currentLine());
    }

    private ContextMenu copyMenu() {
        MenuItem selected = new MenuItem("复制选中代码");
        selected.disableProperty().bind(Bindings.createBooleanBinding(() -> area.getSelection().getLength() == 0,
                area.selectionProperty()));
        selected.setOnAction(e -> copySelection());
        MenuItem all = new MenuItem("复制全部代码");
        all.disableProperty().bind(Bindings.createBooleanBinding(() -> area.getLength() == 0, area.lengthProperty()));
        all.setOnAction(e -> copy.accept(area.getText()));
        MenuItem select = new MenuItem("全选");
        select.disableProperty().bind(all.disableProperty());
        select.setOnAction(e -> area.selectAll());
        return new ContextMenu(selected, all, new SeparatorMenuItem(), select);
    }
    private void copySelection() {
        if (area.getSelection().getLength() > 0) copy.accept(area.getSelectedText());
    }

    private void key(KeyEvent e) {
        cancelReveal();
        if (e.getCode() == KeyCode.C && e.isShortcutDown() && !e.isAltDown() && !e.isShiftDown()) {
            copySelection(); e.consume(); return;
        }
        if (e.getCode() == KeyCode.F && e.isShortcutDown()) {
            find(); e.consume(); return;
        }
        if (e.getCode() == KeyCode.F8 && e.isShortcutDown()) {
            toggle(currentLine()); e.consume(); return;
        }
        if (!area.isEditable() || e.isControlDown() || e.isAltDown()) return;
        if (e.getCode() == KeyCode.ENTER && !e.isShiftDown()) {
            int start = area.getSelection().getStart();
            String s = area.getText(), before = s.substring(s.lastIndexOf('\n', start - 1) + 1, start);
            String indent = before.substring(0, before.length() - before.stripLeading().length());
            boolean brace = before.stripTrailing().endsWith("{");
            boolean block = brace || language == Language.PYTHON && JavaTokens.pythonBlock(before);
            String middle = "\n" + indent + (block ? "    " : "");
            String after = s.substring(area.getSelection().getEnd());
            boolean pair = brace && after.startsWith("}");
            area.replaceSelection(middle + (pair ? "\n" + indent : ""));
            if (pair) area.moveTo(start + middle.length());
            area.requestFollowCaret();
            e.consume();
        } else if (e.getCode() == KeyCode.TAB && !e.isShiftDown()) {
            area.replaceSelection(" ".repeat(4 - area.getCaretColumn() % 4));
            area.requestFollowCaret();
            e.consume();
        }
    }

    private void adjustStops(String old, String text) {
        int marked = errorLine;
        errorLine = 0;
        if (marked > 0) Platform.runLater(() -> refresh(marked));
        if (stops.isEmpty()) return;
        int p = 0, a = old.length(), b = text.length();
        while (p < a && p < b && old.charAt(p) == text.charAt(p)) p++;
        while (a > p && b > p && old.charAt(a - 1) == text.charAt(b - 1)) { a--; b--; }
        int removed = lines(old, p, a), inserted = lines(text, p, b);
        if (removed == inserted) return;
        int first = 1 + lines(old, 0, p);
        if (p > 0 && old.charAt(p - 1) != '\n') first++;
        var shifted = new TreeSet<Integer>();
        for (int line : stops) {
            if (line < first) shifted.add(line);
            else if (line >= first + removed) shifted.add(line - removed + inserted);
        }
        stops.clear();
        stops.addAll(shifted);
        Platform.runLater(() -> { area.setParagraphGraphicFactory(this::gutter); onStops.accept(breakpoints()); });
    }
    private static int lines(String text, int from, int end) {
        int count = 0;
        for (int i = from; i < end; i++) if (text.charAt(i) == '\n') count++;
        return count;
    }

    private void recolour() {
        tokens = new JavaTokens(area.getText(), language, sqlListing);
        left = right = -1;
        if (area.getLength() > 0) area.setStyleSpans(0, tokens.spans);
        dirty = false;
        matchBrackets();
    }
    private void matchBrackets() {
        if (dirty) return;
        int i = area.getCaretPosition() - 1;
        if (tokens.pair(i) == -2) i++;
        if (tokens.pair(i) == -2) i = -1;
        int j = tokens.pair(i);
        if (left == i && right == j) return;
        for (int p : new int[]{left, right}) if (p >= 0 && p < area.getLength()) area.setStyle(p, p + 1, List.of());
        left = i; right = j;
        for (int p : new int[]{i, j}) if (p >= 0 && p < area.getLength())
            area.setStyle(p, p + 1, List.of(j >= 0 ? "j-match" : "j-unmatched"));
    }

    private boolean valid(int line) { return line > 0 && line <= area.getParagraphs().size(); }
    private void mark(int line, int diagnostic, double stepMillis) {
        int lastActive = active, lastError = errorLine;
        active = valid(line) ? line : 0;
        errorLine = valid(diagnostic) ? diagnostic : 0;
        // Treat a source row as one paragraph even when it spans multiple visual lines.
        // Restyling an unchanged paragraph causes needless virtual cell recreation.
        if (lastActive != active || lastError != errorLine) {
            follow.stop();
            if (reduced) slide.finish();
            else slide.move(lastActive, active, stepMillis);
            int old = lastActive + lastError;
            int next = active + errorLine;
            if (old != next) refresh(old);
            refresh(next);
        }
        // A running lesson must not collapse a user's selection, even between mouse down
        // and the first drag. The execution frame belongs to the paragraph, not the caret.
        if (active > 0 && !area.isPressed() && area.getSelection().getLength() == 0 && currentLine() != active) {
            following = true;
            try {
                var paragraph = area.getParagraph(active - 1).getText();
                area.moveTo(active - 1, paragraph.length() - paragraph.stripLeading().length());
            } finally { following = false; }
        }
        requestReveal();
    }
    private void cancelReveal() {
        slide.finish();
        follow.stop();
        revealQueued = false;
    }
    private void requestReveal() {
        if (revealQueued || area.isPressed() || !valid(active + errorLine)) return;
        revealQueued = true;
        area.requestLayout();
    }
    /** An explanation or a wrapped statement can resize the viewport in the same
     * pulse as a step. Use the new dimensions before Flowless paints its cells. */
    private final class FollowArea extends CodeArea {
        private final Region gutterStrip = new Region();
        void installFrame(Region frame) {
            // Behind the virtual cells: the band never tints glyphs or intercepts a drag.
            gutterStrip.setManaged(false);
            gutterStrip.setMouseTransparent(true);
            gutterStrip.getStyleClass().add("j-gutter-strip");
            getChildren().addAll(0, List.of(gutterStrip, frame));
        }
        void gutterWidth(double width) {
            if (width > 0) gutterStrip.resize(width, getHeight());
        }
        @Override protected void layoutChildren() {
            super.layoutChildren();
            boolean landing = revealQueued;
            if (landing) {
                revealQueued = false;
                reveal();
            }
            gutterStrip.resize(gutterStrip.getWidth(), getHeight());
            if (slide.separateLanding()) {
                // Finish positioning the page before the first painted frame.
                follow.stop();
                super.layoutChildren();
                landing = true;
            }
            if (landing) settleLanding();
            slide.layout();
        }
    }
    /** Flowless can revise its scroll offset when it measures newly wrapped rows,
     * especially when a jump reaches the end of a file. Resolve that pending layout
     * and pin a clipped destination before drawing, without waiting for a timer.
     * Only an explicit reveal can move the viewport. Manual scrolling stays put. */
    private void settleLanding() {
        int target = active + errorLine;
        if (!valid(target) || area.getHeight() < 8 || getScene() == null || area.isPressed()) return;
        var bounds = slide.row(target);
        double height = area.getHeight();
        if (bounds == null || bounds.getMinY() < -.5 ||
                (bounds.getHeight() > height && bounds.getMinY() > .5)) {
            area.showParagraphAtTop(target - 1);
        } else if (bounds.getMaxY() > Math.max(height, bounds.getHeight()) + .5) {
            area.showParagraphAtBottom(target - 1);
        }
    }

    private void reveal() {
        int target = active + errorLine;
        if (!valid(target) || area.getHeight() < 8 || getScene() == null) return;
        int index = target - 1;
        var visible = area.allParToVisibleParIndex(index);
        int count = area.getVisibleParagraphs().size();
        if (visible.isPresent() && visible.get() > 0 && visible.get() < count - 1) {
            if (active > 0 && (visible.get() < 3 || visible.get() >= count - 3)) follow.begin(index, false);
            return;
        }
        int first = count > 0 ? area.visibleParToAllParIndex(0) : -1;
        boolean near = count > 0 && index >= first - 1 && index <= area.visibleParToAllParIndex(count - 1) + 1;
        // The first and last virtual paragraphs may only have a few visible pixels.
        // Measure wrapped text rather than estimating its height from a font size.
        var number = area.getParagraphGraphic(index);
        var row = number == null ? null : number.getParent();
        var bounds = row == null ? null : area.sceneToLocal(row.localToScene(row.getLayoutBounds()));
        double height = area.getHeight();
        double rowHeight = bounds == null ? fontPixels * 2.0 : bounds.getHeight();
        boolean fits = visible.isPresent() && bounds != null && bounds.getMinY() >= -.5 && bounds.getMaxY() <= height + .5;
        if (!fits) {
            // Pin the nearest edge. A long jump goes to the middle only when the
            // entire statement can fit below it. Oversize paragraphs show their start.
            if (!near && rowHeight * 2 < height) area.showParagraphAtCenter(index);
            else if (near && index > first && rowHeight < height) area.showParagraphAtBottom(index);
            else area.showParagraphAtTop(index);
        }
        if (active > 0) follow.begin(index, !near);
    }

    /**
     * Move once when fewer than two rows remain, restoring three rows of context.
     * The different thresholds avoid oscillation when a short loop returns to the same edge.
     * During a slide the destination is remeasured as the page moves. At rest
     * the frame belongs to the paragraph and scrolls with it.
     */
    private final class FollowLine extends AnimationTimer {
        private int index = -1;
        private long first, previousTick;
        private int direction, layoutWait;
        private boolean instant;
        void begin(int paragraph, boolean jumped) {
            if (index == paragraph) return;
            stop();
            index = paragraph;
            instant = jumped || reduced;
            start();
        }
        @Override public void stop() {
            super.stop();
            index = -1;
            direction = layoutWait = 0;
            first = previousTick = 0;
        }
        @Override public void handle(long now) {
            if (getScene() == null || active != index + 1 || !valid(active)) { stop(); return; }
            if (area.allParToVisibleParIndex(index).isEmpty()) {
                if (++layoutWait == 2) area.showParagraphInViewport(index);
                if (layoutWait > 2) stop();
                return;
            }
            var graphic = area.getParagraphGraphic(index);
            if (graphic == null || graphic.getParent() == null) { stop(); return; }
            var row = graphic.getParent();
            var bounds = area.sceneToLocal(row.localToScene(row.getLayoutBounds()));
            if (bounds == null || bounds.getHeight() <= 0) { stop(); return; }
            double space = area.getHeight() - bounds.getHeight();
            if (space < 1) { stop(); return; }
            double rowHeight = Math.min(bounds.getHeight(), fontPixels * 1.9);
            double threshold = Math.min(rowHeight * 1.96, space * .24);
            double margin = Math.min(rowHeight * 3, space * .33);
            double top = bounds.getMinY(), bottom = area.getHeight() - bounds.getMaxY();
            if (direction == 0) {
                if (top < threshold) direction = -1;
                else if (bottom < threshold) direction = 1;
                else { stop(); return; }
            }
            double distance = direction < 0 ? Math.min(0, top - margin) : Math.max(0, margin - bottom);
            if (Math.abs(distance) < .75 || Math.abs(distance) > area.getHeight() / 2) { stop(); return; }
            if (first == 0) { first = now; previousTick = now - 8_000_000L; }
            double fraction = (instant || reduced) ? 1 :
                    Math.clamp((now - previousTick) / Math.max(1d, first + 86_000_000d - previousTick), 0, 1);
            previousTick = now;
            area.scrollYBy(distance * (1 - (1 - fraction) * (1 - fraction)));
            if (fraction >= 1) stop();
        }
    }
    private void refresh(int line) {
        if (!valid(line)) return;
        area.setParagraphStyle(line - 1, line == active ? List.of("j-active") :
                line == errorLine ? List.of("j-error") : List.of());
        if (area.allParToVisibleParIndex(line - 1).isPresent()) area.recreateParagraphGraphic(line - 1);
    }
    private void toggle(int line) {
        if (lessonLine != null) { lessonLine.accept(line); return; }
        if (sqlListing) { area.moveTo(line-1,0);area.requestFocus();return; }
        if (!stops.add(line)) stops.remove(line);
        area.recreateParagraphGraphic(line - 1);
        onStops.accept(breakpoints());
    }
    /**
     * All unwrapped paragraphs can be as wide as the longest visible statement. The
     * line number stays aligned with the viewport during horizontal scrolling. Use
     * its exact local offset so both frame edges remain visible without an overlay.
     */
    private final class FrameInsets {
        private final InvalidationListener resize = event -> update();
        private final Rectangle crop = new Rectangle();
        private Region row;
        private Label number;
        private Node text;
        void attach(Region parent, Label label) {
            if (row != null) detach(row);
            row = parent;
            number = label;
            text = row.getChildrenUnmodifiable().stream()
                    .filter(child -> child.getStyleClass().contains("paragraph-text")).findFirst().orElse(null);
            row.widthProperty().addListener(resize);
            row.heightProperty().addListener(resize);
            number.layoutXProperty().addListener(resize);
            number.widthProperty().addListener(resize);
            if (text != null) text.layoutXProperty().addListener(resize);
            update();
        }
        void detach(Node old) {
            if (row == null || old != row) return;
            row.widthProperty().removeListener(resize);
            row.heightProperty().removeListener(resize);
            number.layoutXProperty().removeListener(resize);
            number.widthProperty().removeListener(resize);
            if (text != null) {
                text.layoutXProperty().removeListener(resize);
                if (text.getClip() == crop) text.setClip(null);
            }
            row.setBackground(null);
            row = null;
            number = null;
            text = null;
        }
        void update() {
            if (row == null) return;
            var background = framePalette.getBackground();
            if (background == null || background.getFills().size() != 2) return;
            double left = Math.max(0, number.getLayoutX());
            double right = Math.max(0, row.getWidth() - number.getLayoutX() - area.getWidth());
            if (left < .01 && right < .01) {
                if (text != null && text.getClip() == crop) text.setClip(null);
                row.setBackground(slide.moving() ? null : background);
            } else {
                // The active gutter is transparent so the row's rounded border spans it.
                // Keep translated glyphs out of the fixed line number and the right border.
                if (text != null && (text.getClip() == null || text.getClip() == crop)) {
                    crop.setX(Math.max(0, left + number.getWidth() - text.getLayoutX()));
                    crop.setY(0);
                    crop.setWidth(Math.max(0, area.getWidth() - number.getWidth() - 8));
                    crop.setHeight(Math.max(0, row.getHeight()));
                    if (text.getClip() != crop) text.setClip(crop);
                }
                var border = background.getFills().getFirst();
                var fill = background.getFills().getLast();
                row.setBackground(slide.moving() ? null : new Background(
                        new BackgroundFill(border.getFill(), border.getRadii(), new Insets(0, right + 6, 0, left + 6)),
                        new BackgroundFill(fill.getFill(), fill.getRadii(), new Insets(1, right + 7, 1, left + 7))));
            }
        }
    }
    private Node gutter(int index) {
        int line = index + 1;
        Label label = new Label(Integer.toString(line));
        label.setAccessibleText("第 " + line + " 行" + (lessonLine!=null ? "，点击定位讲解" :
                sqlListing ? "，点击移动光标" : stops.contains(line) ? "，点击移除断点" : "，点击添加断点"));
        label.setMaxHeight(Double.MAX_VALUE);
        label.setAlignment(Pos.CENTER_RIGHT);
        label.setCursor(Cursor.HAND);
        label.getStyleClass().add("j-gutter");
        label.widthProperty().addListener((obs, old, width) -> area.gutterWidth(width.doubleValue()));
        // At the left edge the shared strip is visible through the line numbers.
        // A horizontally scrolled paragraph needs an opaque gutter over its text.
        label.layoutXProperty().addListener((obs, old, x) -> {
            if ((old.doubleValue() > .01) == (x.doubleValue() > .01)) return;
            if (x.doubleValue() > .01) label.getStyleClass().add("j-gutter-cover");
            else label.getStyleClass().remove("j-gutter-cover");
        });
        // RichTextFX virtualises rows and can recycle a paragraph box. Attach and retire
        // the frame with the line-number graphic. The old graphic cannot clear a newer row.
        label.parentProperty().addListener((obs, old, parent) -> {
            if (old != null && old.getProperties().remove(ROW_OWNER, label)) {
                insets.detach(old);
                old.pseudoClassStateChanged(EXECUTING, false);
            }
            if (parent != null) {
                parent.getProperties().put(ROW_OWNER, label);
                if (line == active && parent instanceof Region row) insets.attach(row, label);
                else insets.detach(parent);
                parent.pseudoClassStateChanged(EXECUTING, line == active);
            }
        });
        if (line == active) label.getStyleClass().add("j-gutter-active");
        if (line == errorLine) label.getStyleClass().add("j-gutter-error");
        if (stops.contains(line)) label.getStyleClass().add("j-breakpoint");
        label.addEventFilter(MouseEvent.MOUSE_PRESSED, e -> {
            if (e.getButton() == MouseButton.PRIMARY) { toggle(line); e.consume(); }
        });
        return label;
    }
}
