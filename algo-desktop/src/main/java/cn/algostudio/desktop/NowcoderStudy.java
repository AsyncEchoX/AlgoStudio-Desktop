package cn.algostudio.desktop;

import cn.algostudio.core.*;
import cn.algostudio.debugger.JavaEditor;
import cn.algostudio.engine.Player;
import javafx.animation.PauseTransition;
import javafx.application.Platform;
import javafx.scene.Node;
import javafx.scene.control.*;
import javafx.scene.input.*;
import javafx.scene.layout.*;
import javafx.util.Duration;
import java.util.*;
import static cn.algostudio.desktop.Fx.*;

/** An original worked example with indexed animations and a lab for supported runtimes. */
final class NowcoderStudy extends BorderPane {
    private final AlgoStudio app;
    private final NowcoderBank.Task task;
    private final NowcoderGuide guide;
    private final Runnable exit;
    private final JavaEditor editor = id(new JavaEditor(), "nc-code");
    private final VBox article = style(new VBox(12), "nc-reading");
    private final ScrollPane text = id(scroll(article), "nc-article");
    private final SplitPane split = id(new SplitPane(), "nc-study-columns");
    private final Label index = id(label("", "small", "bold"), "nc-index");
    private final Label heading = id(para("", "subtitle"), "nc-step-heading");
    private final Label body = para("", "prose");
    private final VBox image = new VBox();
    private final Slider seek = id(new Slider(0, 1, 0), "nc-seek");
    private final Button start = id(btn("播放", this::toggle, "small", "primary"), "nc-play");
    private final Button previous = id(icon("prev", "上一步", () -> jump(this.position - 1)), "nc-prev");
    private final Button next = id(icon("next", "下一步", () -> jump(this.position + 1)), "nc-next");
    private final Button lesson = id(btn("逐步讲解", () -> page(false), "small"), "nc-walk");
    private final Button notes = id(btn("题意与解法", () -> page(true), "small"), "nc-notes");
    private final Button done = id(btn("标为已学", this::markDone, "small"), "nc-done");
    private final Button lab = id(btn("送到实验室", this::laboratory, "small"), "nc-lab");
    private final Label language = id(label("", "small", "green", "bold"), "nc-language");
    private final Button query = id(btn("手写 SQL", this::beginSql, "small"), "nc-sql");
    private final SplitPane sqlColumns = new SplitPane();
    private SqlPractice practice;
    private HBox transport;
    private final PauseTransition clock = new PauseTransition();
    private final ComboBox<String> variants;
    private NowcoderGuide.Example example;
    private InterviewLesson.Picture picture;
    private int position;
    private double rate;
    private boolean playing, adjusting, reading;

    NowcoderStudy(AlgoStudio app, NowcoderBank.Task task, Runnable exit) {
        this.app = app; this.task = task; this.exit = exit;
        guide = NowcoderGuide.load(task.target());
        getStyleClass().addAll("interview", "nc-study");
        setMinSize(0, 0);
        var methods = guide.variants();
        String method = app.store.get("nc-method", task.id(), methods.getFirst());
        variants = id(combo(methods, methods.contains(method) ? method : methods.getFirst(), x -> choose()), "nc-variant");
        // Prefer the longest method name. A narrow window can still shrink this control.
        variants.setMinWidth(128);
        show(variants, methods.size() > 1);
        var name = label(task.heading(), "subtitle");
        name.setMinWidth(0); hint(name, task.lessonTitle().isBlank() ? task.name() : task.name() + "\n" + task.heading());
        setTop(style(row(10, id(action("prev", "返回题单", exit, "flat", "small"), "nc-return"),
                name, spacer(), variants, done), "nc-study-toolbar"));
        updateDone();
        var material = new BorderPane(text);
        material.setTop(style(row(8, notes, lesson), "nc-study-toolbar"));
        material.setMinSize(255, 0);
        var copy = btn("复制", this::copy, "flat", "small");
        hint(lab, "在代码实验室中编辑、运行或逐行调试这个样例");
        hint(query, "写自己的查询，对照两组输入和预期结果");
        var wrap = new CheckBox("换行"); wrap.setSelected(!app.store.flag("nc", "no-wrap"));
        editor.setWrapText(wrap.isSelected());
        wrap.setOnAction(e -> {
            editor.setWrapText(wrap.isSelected());
            app.store.put("nc", "no-wrap", !wrap.isSelected());
        });
        var code = new BorderPane(editor);
        code.setTop(style(row(6, language, spacer(), wrap, copy, lab, query), "nc-study-toolbar"));
        code.setMinSize(333, 0);
        split.getItems().setAll(material, code); split.setMinSize(0, 0);
        split.setDividerPositions(app.position("nc-study", .43));
        split.getDividers().getFirst().positionProperty().addListener((o,a,b) -> {
            if (split.getWidth() > 700) app.savePosition("nc-study", b.doubleValue());
        });
        setCenter(split);
        var speeds = Player.SPEEDS.stream().map(PlaybackRates::label).toList();
        rate = app.store.real("nc", "speed", 1.0);
        if (!Player.SPEEDS.contains(rate)) rate = 1;
        var speed = id(combo(speeds, PlaybackRates.label(rate), value -> {
            rate = Player.SPEEDS.get(speeds.indexOf(value));
            app.store.put("nc", "speed", rate);
            if (playing) schedule();
        }), "nc-rate");
        speed.setMinWidth(78);
        seek.setMinWidth(24); seek.setMaxWidth(Double.MAX_VALUE); HBox.setHgrow(seek, Priority.ALWAYS);
        seek.setBlockIncrement(1);
        seek.valueProperty().addListener((o,a,b) -> {
            if (!adjusting && example != null) jump((int)Math.round(b.doubleValue()));
        });
        seek.valueChangingProperty().addListener((o,a,b) -> { if (b) pause(); else sync(); });
        clock.setOnFinished(e -> {
            if (!playing || getScene() == null) { pause(); return; }
            display(position + 1);
            if (position + 1 >= example.steps().size()) pause(); else schedule();
        });
        var first = icon("first", "回到开头", () -> jump(0));
        var last = icon("last", "转到末步", () -> jump(Integer.MAX_VALUE));
        transport = style(row(8, first, previous, start, next, last, seek, index, speed), "nc-study-controls");
        setBottom(transport);
        theme(); choose();
    }

    private String progressKey() { return task.id() + "-" + example.variant(); }
    private void choose() {
        if (adjusting) return;
        pause();
        var variant = variants.getValue();
        hint(variants, variant + "\n选择题目的不同条件或解法");
        var target = guide.example(variant);
        if (writing()) endSql();
        var origin = editor.highlightBounds();
        boolean sameProblem = example != null && example.variant().equals(variant);
        example = target;
        language.setText(example.language().label);
        app.store.put("nc-method", task.id(), variant);
        int saved = sameProblem ? position : (int)app.store.number("nc-step", progressKey(), 0);
        adjusting = true; seek.setMax(example.steps().size() - 1); adjusting = false;
        show(lab, !example.sql());
        show(query, example.sql() && example.exercise() != null);
        editor.showLesson(example.code(), example.sql(), line -> jump(example.nearest(line, position)));
        picture = null;
        position = Math.clamp(saved, 0, example.steps().size() - 1);
        page(reading);
        if (!reading) origin.ifPresent(b -> editor.slideFrom(b, interval()));
    }

    private void page(boolean full) {
        pause();
        reading = full;
        notes.getStyleClass().removeAll("primary");
        lesson.getStyleClass().removeAll("primary");
        (full ? notes : lesson).getStyleClass().add("primary");
        text.setVvalue(0);
        if (full) {
            var block = new VBox(9, paragraph("题意", guide.prompt()), paragraph(guide.form(), guide.idea()),
                    paragraph(guide.concept() ? "为什么" : "正确性", guide.proof()),
                    paragraph(guide.concept() ? "实践取舍" : "复杂度", guide.complexity()),
                    paragraph(guide.concept() ? "常见误区" : "边界条件", guide.boundary()));
            int n = 1;
            for (var check : example.checks()) {
                var input = check.input().strip();
                block.getChildren().add(paragraph("验证 " + n++, (input.isBlank() ? "使用代码中的演示数据" : "输入\n" + input)
                        + "\n预期输出\n" + check.output().strip()));
                if (!input.isBlank() && !example.sql())
                    block.getChildren().add(btn("用这组输入练习", () -> laboratory(check), "small"));
            }
            var url = guide.reference();
            if (NowcoderGuide.referenceAllowed(url)) {
                var ref = action("link", "查阅参考文档", () -> app.openWeb(url, "参考文档"), "flat", "small");
                hint(ref, url);
                block.getChildren().add(ref);
            }
            article.getChildren().setAll(block);
            return;
        }
        article.getChildren().setAll(heading, body, image, paragraph(guide.form(), guide.idea()),
                paragraph(guide.concept() ? "实践取舍" : "复杂度", guide.complexity()));
        if (!example.demo().input().isBlank())
            article.getChildren().add(paragraph("样例输入", example.demo().input().strip()));
        article.getChildren().add(paragraph("样例输出", example.demo().output().strip()));
        display(position);
    }

    private VBox paragraph(String title, String explanation) {
        return new VBox(5, label(title, "green", "bold"), para(explanation, "prose"));
    }
    private void markDone() {
        app.store.put("nc-done", task.id(), !app.store.flag("nc-done", task.id()));
        updateDone();
    }
    private void updateDone() { done.setText(app.store.flag("nc-done", task.id()) ? "✓ 已学" : "标为已学"); }
    private double interval() { return 1800.0 / rate; }
    private void schedule() { clock.setDuration(Duration.millis(interval())); clock.playFromStart(); }
    void pause() {
        clock.stop(); playing = false; start.setText("播放");
        if (writing()) practice.cancel();
    }
    private void toggle() {
        if (playing) { pause(); return; }
        if (reading) page(false);
        if (position + 1 >= example.steps().size()) display(0);
        playing = true; start.setText("暂停"); schedule();
    }
    private void jump(int n) {
        pause();
        if (reading) page(false);
        display(n);
    }
    private void sync() {
        if (seek.isValueChanging()) return;
        adjusting = true; seek.setValue(position); adjusting = false;
    }
    private void display(int nextIndex) {
        var steps = example.steps();
        position = Math.clamp(nextIndex, 0, steps.size() - 1);
        var step = steps.get(position);
        app.store.put("nc-step", progressKey(), position);
        heading.setText(step.title());
        body.setText(step.text());
        editor.highlight(step.line(), interval());
        index.setText((position + 1) + " / " + steps.size());
        seek.setAccessibleText("第 " + (position + 1) + " 步");
        previous.setDisable(position == 0); next.setDisable(position + 1 == steps.size());
        image.getChildren().setAll(InterviewDiagram.picture(step.picture(), picture, image.getWidth(), app.reduced));
        picture = step.picture();
        text.setVvalue(0); sync();
    }
    void keys(KeyEvent event) {
        if (writing()) {
            if (event.getCode() == KeyCode.ESCAPE) { endSql(); event.consume(); }
            else if (event.isControlDown() && event.getCode() == KeyCode.ENTER) {
                practice.submit(false); event.consume();
            }
            return;
        }
        if (event.getCode() == KeyCode.ESCAPE) { exit.run(); event.consume(); return; }
        if (event.isControlDown() && event.getCode() == KeyCode.ENTER) {
            if (lab.isVisible()) laboratory();
            else if (query.isVisible()) beginSql();
            event.consume(); return;
        }
        for (Node node = getScene().getFocusOwner(); node != null; node = node.getParent()) {
            if ((node instanceof TextInputControl t && t.isEditable()) || node instanceof ComboBoxBase<?>) return;
        }
        switch (event.getCode()) {
            case F8, RIGHT -> jump(position + 1);
            case LEFT -> jump(position - 1);
            case SPACE -> toggle();
            case HOME -> jump(0);
            case END -> jump(Integer.MAX_VALUE);
            default -> { return; }
        }
        event.consume();
    }
    void theme() {
        editor.setLight(app.light); editor.setFontSize(app.fontSize); editor.setReduced(app.reduced);
        if (practice != null) practice.theme();
    }
    void reveal() {
        Platform.runLater(() -> {
            if (getScene() != null) editor.highlight(example.steps().get(position).line(), interval());
        });
    }
    void resetLayout() { split.setDividerPositions(.43); sqlColumns.setDividerPositions(.43); }
    void find() { if (writing()) practice.find(); else editor.find(); }
    void export() {
        var lang = example.language();
        String name = example.sql() ? "example.sql" : AlgoStudio.sourceName(Language.JAVA, example.code());
        app.write("导出 " + lang.label + " 源码", lang.extension, name,
                writing() ? practice.editor.getCode() : example.code());
    }
    private boolean writing() { return practice != null && practice.mounted(); }
    private void beginSql() {
        if (writing() || !example.sql() || example.exercise() == null) return;
        pause();
        if (practice == null) {
            practice = new SqlPractice(app, this::copyText, () -> {
                app.store.put("nc-done", task.id(), true); updateDone();
            });
            var inputs = new BorderPane(practice.guide);
            inputs.setTop(style(row(8, id(action("prev", "返回讲解", this::endSql, "flat", "small"), "nc-sql-return"),
                    label("两组样例", "bold")), "nc-study-toolbar"));
            inputs.setMinSize(220, 0);
            var code = new BorderPane(practice.editor); code.setTop(practice.tools);
            code.setMinSize(325, 0);
            sqlColumns.getItems().setAll(inputs, code);
            sqlColumns.setDividerPositions(.43);
            sqlColumns.setMinWidth(0);
        }
        practice.mount(sqlColumns, SqlExercise.find(example.exercise()), 0);
        setCenter(practice.split);
        setBottom(practice.actions);
    }
    private void endSql() {
        practice.unmount();
        setCenter(split);
        setBottom(transport);
        reveal();
    }
    private void copy() { copyText(example.code()); }
    private void copyText(String value) {
        var data = new ClipboardContent(); data.putString(value);
        app.toast(Clipboard.getSystemClipboard().setContent(data) ? "已复制" : "未能访问剪贴板");
    }
    private void laboratory() { laboratory(example.demo()); }
    private void laboratory(NowcoderGuide.Check check) {
        pause();
        if (!example.sql() && app.switchLanguage(Language.JAVA))
            app.loadLab(example.code(), check.input(), Set.of(), false);
    }
}
