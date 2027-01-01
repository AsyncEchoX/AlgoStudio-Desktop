package cn.algostudio.desktop;

import cn.algostudio.library.Catalog;
import javafx.geometry.*;
import javafx.scene.control.*;
import javafx.scene.input.*;
import javafx.scene.layout.*;
import java.util.*;

import static cn.algostudio.desktop.Fx.*;
import static cn.algostudio.desktop.NowcoderBank.*;

/** Supplementary interview questions and their references, separate from CodeTop company filters. */
final class NowcoderView extends BorderPane {
    static final String GROUP = "nowcoder-stars";
    private static final String ANY = "全部题目", LOCAL = "当前 ≥ 3 篇", GLOBAL = "全样本 ≥ 3 篇",
            NEW = "本次新增", LINKED = "原库可练", SEEN = "仅题目记录", STARRED = "我的收藏",
            NEW_HERE = "新增且当前 ≥ 3 篇";
    private final AlgoStudio app;
    private final NowcoderBank bank;
    private final TextField search = id(new TextField(), "nc-search");
    private final ListView<Entry> tasks = id(new ListView<>(), "nc-tasks");
    private final ListView<Evidence> evidence = id(new ListView<>(), "nc-evidence");
    private final BorderPane questions = style(new BorderPane(tasks), "nc-question-list");
    private final BorderPane details = style(new BorderPane(), "nc-details");
    private final BorderPane browser = new BorderPane();
    private final SplitPane columns = id(new SplitPane(), "nc-columns");
    private final Label scopeName = id(label("", "subtitle"), "nc-scope");
    private final Label stats = id(label("", "small", "muted"), "nc-stats");
    private final Label result = label("", "small", "muted");
    private final Label selectedTitle = id(para("", "nc-detail-title"), "nc-detail-title");
    private final Label selectedInfo = id(para("", "green", "bold", "small"), "nc-counts");
    private final Label explanation = para("", "small", "muted");
    private final Label listTitle = label("", "nc-kicker");
    private final Button open = id(btn("打开讲解", this::openSelection, "primary", "small"), "nc-open");
    private final Button star = id(btn("收藏", this::star, "small"), "nc-star");
    private final Button allPosts = id(btn("查看全部面经", this::toggleSources, "small", "flat"), "nc-all-posts");
    private final ComboBox<String> year, mode, family;
    private final ComboBox<String> filter;
    private final VBox topicInfo;
    private final ScrollPane header;
    private final Button copy = btn("复制链接", this::copySources, "small", "flat");
    private Scope scope;
    private boolean updating, inspectAll;
    private NowcoderStudy study;

    NowcoderView(AlgoStudio app, NowcoderBank bank) {
        this.app = app;
        this.bank = bank;
        getStyleClass().add("nowcoder");
        setMinSize(0, 0);
        var years = new ArrayList<>(List.of(YEARS));
        years.addAll(bank.years());
        year = id(combo(years, YEARS, x -> { if (!updating) selectScope(); }), "nc-year");
        filter = id(combo(List.of(ANY, LOCAL, GLOBAL, NEW, LINKED, SEEN, STARRED, NEW_HERE), ANY,
                x -> { if (!updating) refillTasks(); }), "nc-filter");
        mode = id(combo(MODES, PRACTICE, x -> { if (!updating) selectScope(); }), "nc-mode");
        family = id(combo(bank.families(), ALL_FAMILIES, x -> { if (!updating) selectScope(); }), "nc-family");
        mode.setPrefWidth(111);
        family.setPrefWidth(117);
        hint(mode, "全部实作包括现场编程、备选编程、口述解题、读代码、智力推理、设计与实操和 AI 辅助。选择全部形式可同时查看专项问答。");
        hint(family, "按题目的主要知识点筛选。现场编程和口述题可落在同一知识点。");
        year.setPrefWidth(100);
        filter.setPrefWidth(138);
        hint(year, "按牛客原帖的发布日期筛选");
        hint(filter, "每篇面经对同一道题最多计一次。新增讲解按全样本的出现篇数决定。\n选“现场编程”和“新增且当前 ≥ 3 篇”，只看手写达到门槛的新题。");
        search.setPromptText("题名、讲解或力扣编号");
        search.setMinWidth(62);
        search.setMaxWidth(Double.MAX_VALUE);
        HBox.setHgrow(search, Priority.ALWAYS);
        var waitSearch = debounce(120, this::refillTasks);
        search.textProperty().addListener((o,a,b) -> { if (!updating) waitSearch.playFromStart(); });
        search.setOnAction(e -> { waitSearch.stop(); refillTasks(); tasks.requestFocus(); });
        tasks.setCellFactory(list -> new TaskCell());
        evidence.setCellFactory(list -> new SourceCell());
        for (ListView<?> list : List.of(tasks, evidence)) {
            list.setMinSize(0, 0);
            list.setMaxSize(Double.MAX_VALUE, Double.MAX_VALUE);
            list.setFocusTraversable(true);
        }
        tasks.setFixedCellSize(62);
        evidence.setFixedCellSize(61);
        tasks.setPlaceholder(para("没有匹配的题目\n试试清除筛选条件", "muted"));
        evidence.setPlaceholder(label("无可显示的面经", "muted"));
        tasks.getSelectionModel().selectedItemProperty().addListener((o,old,item) -> {
            if (updating || item == null) return;
            inspectAll = false;
            refreshDetail();
        });
        tasks.setOnKeyPressed(e -> {
            if (e.getCode() == KeyCode.ENTER) { inspectAll = false; openSelection(); e.consume(); }
        });
        evidence.setOnKeyPressed(e -> {
            if (e.getCode() == KeyCode.ENTER && evidence.getSelectionModel().getSelectedItem() != null) {
                visit(evidence.getSelectionModel().getSelectedItem()); e.consume();
            }
        });

        var reset = id(icon("reset", "清除所有筛选", this::resetFilters), "nc-reset");
        var about = id(btn("口径", this::methods, "flat", "small"), "nc-methods");
        var heading = row(10, scopeName, stats, spacer(), allPosts, about);
        var toolbar = row(7, search, family, mode, year, filter, reset);
        browser.setTop(style(new VBox(8, heading, toolbar), "nc-heading"));
        browser.setMinSize(0, 0);
        var orderLabel = label("出现篇数 ↓", "muted", "small");
        hint(orderLabel, "按当前筛选下的去重篇数从多到少排列。篇数相同时先看全样本频次，再按题名排列。");
        questions.setTop(style(row(4, result, spacer(), orderLabel), "nc-list-header"));
        questions.setMinSize(217, 0);
        details.setMinSize(280, 0);
        var actions = row(8, open, star);
        topicInfo = style(new VBox(7, selectedTitle, selectedInfo, explanation, actions), "nc-task-info");
        header = scroll(topicInfo);
        header.setFitToWidth(true);
        header.setMinHeight(40);
        header.setPrefHeight(USE_COMPUTED_SIZE);
        var sourcesHead = style(row(4, listTitle, spacer(), copy), "nc-source-header");
        details.setTop(new VBox(header, sourcesHead));
        details.setCenter(evidence);
        details.heightProperty().addListener((o,a,b) -> header.setMaxHeight(Math.max(54, b.doubleValue() * .50)));
        columns.getItems().setAll(questions, details);
        columns.setMinSize(0, 0);
        columns.setDividerPositions(app.position("nc-columns", .45));
        columns.getDividers().getFirst().positionProperty().addListener((o,a,b) -> {
            if (columns.getWidth() > 660) app.savePosition("nc-columns", b.doubleValue());
        });
        browser.setCenter(columns);
        setCenter(browser);
        widthProperty().addListener((o,a,b) -> {
            double w = b.doubleValue();
            if (!inspectAll) allPosts.setText(w < 1020 ? "面经" : "查看全部面经");
        });
        hint(allPosts, "查看当前年份范围内的所有面经，包括未披露具体手写题的原帖");
        hint(copy, "复制下方所有面经的编号、日期、公司和牛客原帖链接");
        selectScope();
    }

    void resetLayout() {
        if (study != null) study.resetLayout();
        if (!columns.getItems().contains(questions)) toggleSidebar();
        columns.setDividerPositions(.45);
    }

    void toggleSidebar() {
        if (study != null) { back(); return; }
        if (columns.getItems().contains(questions)) columns.getItems().remove(questions);
        else {
            columns.getItems().addFirst(questions);
            columns.setDividerPositions(app.position("nc-columns", .45));
        }
    }

    int size() { return bank.size(); }

    void find() {
        if (study != null) study.find();
        else {
            if (!columns.getItems().contains(questions)) toggleSidebar();
            search.requestFocus(); search.selectAll();
        }
    }

    void keys(KeyEvent event) {
        if (study != null) { study.keys(event); return; }
        if (event.getCode() == KeyCode.ESCAPE && inspectAll) {
            toggleSources(); event.consume();
        }
    }

    void theme() { if (study != null) study.theme(); }
    void suspend() { if (study != null) study.pause(); }
    void reveal() { if (study != null) study.reveal(); }
    void export() {
        if (study != null) study.export();
        else app.toast("打开一份讲解后，可以导出其中的示例代码。");
    }

    private void resetFilters() {
        updating = true;
        year.setValue(YEARS); family.setValue(ALL_FAMILIES); mode.setValue(PRACTICE); filter.setValue(ANY); search.clear();
        updating = false;
        inspectAll = false;
        selectScope();
    }

    private void selectScope() {
        scope = bank.scope(year.getValue(), mode.getValue(), family.getValue());
        scopeName.setText("面经题与出处");
        stats.setText(scope.reports().size() + " 篇面经  ·  " + scope.withTasks() + " 篇符合题型与形式");
        hint(stats, "左侧数字为年份内面经总数。右侧数字按题型和考查形式统计，未披露具体题目的面经只计入总数。");
        allPosts.setDisable(scope.reports().isEmpty());
        refillTasks();
    }

    private void refillTasks() {
        if (scope == null) return;
        String q = search.getText();
        var prev = tasks.getSelectionModel().getSelectedItem();
        String id = prev == null ? "" : prev.task().id();
        var visible = scope.entries().stream().filter(e -> switch (filter.getValue()) {
            case LOCAL -> e.count() >= THRESHOLD;
            case GLOBAL -> e.total() >= THRESHOLD;
            case NEW -> e.task().kind() == Kind.NEW;
            case NEW_HERE -> e.task().kind() == Kind.NEW && e.count() >= THRESHOLD;
            case LINKED -> e.task().existing();
            case SEEN -> e.task().kind() == Kind.SEEN;
            case STARRED -> app.store.flag(GROUP, e.task().id());
            default -> true;
        }).filter(NowcoderBank.search(q)).toList();
        result.setText(visible.size() + " / " + scope.entries().size() + " 题");
        updating = true;
        tasks.getItems().setAll(visible);
        if (visible.isEmpty()) tasks.getSelectionModel().clearSelection();
        else {
            var selected = visible.stream().filter(e -> e.task().id().equals(id)).findFirst().orElse(visible.getFirst());
            tasks.getSelectionModel().select(selected);
            tasks.scrollTo(selected);
        }
        updating = false;
        inspectAll = false;
        refreshDetail();
    }

    private void toggleSources() { inspectAll = !inspectAll; refreshDetail(); }

    private void refreshDetail() {
        Entry entry = tasks.getSelectionModel().getSelectedItem();
        boolean showOverview = inspectAll || entry == null;
        if (showOverview) {
            selectedTitle.setText("牛客面经明细");
            selectedInfo.setText("所选年份共 " + scope.reports().size() + " 篇，包含未披露具体题目的原帖");
            explanation.setText(entry == null ? "可更换年份或题目筛选条件。" : "点击题目可查看它的来源，双击原帖可在浏览器打开。");
            listTitle.setText("全部面经");
            evidence.getItems().setAll(scope.reports().stream().map(r -> new Evidence(r, "", "")).toList());
        } else {
            var t = entry.task();
            selectedTitle.setText(t.name());
            selectedInfo.setText("当前 " + entry.count() + " 篇  ·  全样本 " + entry.total()
                    + " 篇，其中现场编程 " + entry.written() + " 篇");
            String note = t.hint();
            if (!t.lessonTitle().isBlank()) note = t.lessonTitle() + (note.isBlank() ? "" : "\n" + note);
            if (t.kind() == Kind.SEEN) note += (note.isEmpty() ? "" : "\n") + "全样本少于 3 篇，仅保留题目和出处。";
            explanation.setText(note);
            open.setText(switch (t.kind()) {
                case ALGO -> "打开算法课";
                case INTERVIEW -> "打开面试讲解";
                case NEW -> "学习新题";
                case SEEN -> "";
            });
            show(open, t.kind() != Kind.SEEN);
            star.setText(app.store.flag(GROUP, t.id()) ? "已收藏" : "收藏");
            listTitle.setText("原帖 · " + entry.count() + " 篇");
            evidence.getItems().setAll(entry.sources());
        }
        show(topicInfo.getChildren().getLast(), !showOverview);
        show(explanation, !explanation.getText().isBlank());
        allPosts.setText(inspectAll && entry != null ? "返回题目" : getWidth() < 1020 ? "面经" : "查看全部面经");
        copy.setDisable(evidence.getItems().isEmpty());
        header.setVvalue(0);
        if (!evidence.getItems().isEmpty()) evidence.scrollTo(0);
    }

    private void star() {
        var chosen = tasks.getSelectionModel().getSelectedItem();
        if (chosen == null) return;
        String key = chosen.task().id();
        app.store.put(GROUP, key, !app.store.flag(GROUP, key));
        if (filter.getValue().equals(STARRED)) refillTasks();
        else { tasks.refresh(); refreshDetail(); }
    }

    private void openSelection() {
        var selected = tasks.getSelectionModel().getSelectedItem();
        if (selected == null) return;
        var task = selected.task();
        switch (task.kind()) {
            case ALGO -> app.open(Catalog.get(task.target()));
            case INTERVIEW -> {
                app.switchTo(AlgoStudio.ScreenMode.INTERVIEW);
                app.interview.jump(task.target());
            }
            case NEW -> {
                study = new NowcoderStudy(app, task, this::back);
                setCenter(study);
                study.reveal();
            }
            case SEEN -> { refreshDetail(); evidence.requestFocus(); }
        }
    }

    private void back() {
        if (study == null) return;
        study.pause(); study = null;
        setCenter(browser);
        if (!columns.getItems().contains(questions)) toggleSidebar();
        tasks.requestFocus();
    }

    private void methods() {
        var dialog = new Dialog<Void>();
        Fx.dialog(dialog, app.window, "牛客面经题 · 统计口径");
        var content = new VBox(10, para("牛客公开技术面经，按原帖首次发布时间筛选 2024 至 2026 年。每篇只记录一个面试对象，原帖未说明公司时标记为未披露。"),
                para("按当前筛选下的出现篇数降序排列。同频先看全样本篇数，再按题名排列。CodeTop 公司榜使用独立来源与频次。"),
                para("同篇同题只记一次。现场编程包括明确列出的编程题、算法题和 SQL 实作。多选一时，未选或未交代选了哪道的题列为备选编程。口述、智力、读代码、设计、AI 辅助和专项问答分别统计。单独的笔试回忆和无法辨认的题目不计频次。"),
                para("每条题目可查看关联原帖。行号以采集时正文去除空行后的段落为准，网页编辑或重新排版可能改变位置。"),
                para("新增讲解需要在全部 " + String.format(Locale.US, "%,d", bank.size()) + " 篇里至少出现 3 次，且原题库没有对应解法。样本为定向检索，频次不能推算面试概率。", "muted"));
        content.setPrefWidth(440);
        dialog.getDialogPane().setContent(content);
        dialog.getDialogPane().getButtonTypes().add(ButtonType.CLOSE);
        dialog.showAndWait();
    }

    private void copySources() {
        var lines = new StringJoiner("\n");
        for (var example : evidence.getItems()) {
            var p = example.report();
            lines.add(String.join("\t", p.id(), p.date().toString(), p.description(), p.url(), example.lines(), example.mode()));
        }
        copyText(lines.toString());
    }

    private void copyText(String value) {
        var content = new ClipboardContent(); content.putString(value);
        app.toast(Clipboard.getSystemClipboard().setContent(content) ? "已复制到剪贴板" : "未能访问剪贴板");
    }

    private void visit(Evidence item) { app.openWeb(item.report().url(), "牛客原帖"); }

    static Label cellLabel(String... styles) {
        var label = style(new Label(), styles);
        label.setMinWidth(0); label.setMaxWidth(Double.MAX_VALUE);
        HBox.setHgrow(label, Priority.ALWAYS);
        return label;
    }

    abstract static class Row<T> extends ListCell<T> {
        private final Region graphic;
        Row(Region content) {
            graphic = content;
            setContentDisplay(ContentDisplay.GRAPHIC_ONLY);
            setMinWidth(0); setPrefWidth(0);
            setAlignment(Pos.CENTER_LEFT);
            graphic.setMaxWidth(Double.MAX_VALUE);
            graphic.setMinWidth(0);
            graphic.prefWidthProperty().bind(widthProperty().subtract(24));
        }
        @Override protected void updateItem(T item, boolean empty) {
            super.updateItem(item, empty);
            if (empty || item == null) { setGraphic(null); setTooltip(null); return; }
            paint(item); setGraphic(graphic);
        }
        abstract void paint(T value);
    }

    private final class TaskCell extends Row<Entry> {
        private final Label name, info, total;
        TaskCell() { this(cellLabel("nc-row-title", "bold"), cellLabel("muted", "small"),
                cellLabel("green", "bold", "nc-num")); }
        private TaskCell(Label name, Label info, Label total) {
            this(new VBox(4, name, info), name, info, total);
        }
        private TaskCell(VBox text, Label name, Label info, Label total) {
            super(row(8, text, total)); this.name = name; this.info = info; this.total = total;
            text.setMinWidth(0); text.setAlignment(Pos.CENTER_LEFT); HBox.setHgrow(text, Priority.ALWAYS);
            HBox.setHgrow(total, Priority.NEVER); total.setMinWidth(USE_PREF_SIZE);
            setOnMouseClicked(e -> {
                if (isEmpty() || e.getButton() != MouseButton.PRIMARY) return;
                if (inspectAll) { inspectAll = false; refreshDetail(); }
                if (e.getClickCount() == 2) openSelection();
            });
        }
        @Override void paint(Entry entry) {
            var task = entry.task();
            name.setText((app.store.flag(GROUP, task.id()) ? "★  " : "") + task.name());
            String meta = task.kind().label + "  ·  " + task.family() + (task.family().equals(task.category()) ? "" : "  ·  " + task.category());
            if (!task.match().isBlank()) meta += "  ·  " + task.match();
            info.setText(meta); total.setText(String.valueOf(entry.count()));
            setAccessibleText(task.name() + "，出现 " + entry.count() + " 篇，" + meta);
            hint(this, task.name() + "\n" + meta + "\n本范围 " + entry.count() + " 篇，全样本 " + entry.total() + " 篇");
        }
    }

    private final class SourceCell extends Row<Evidence> {
        private final Label name, meta;
        SourceCell() { this(cellLabel("nc-row-title"), cellLabel("muted", "small"), new Button("原帖")); }
        private SourceCell(Label name, Label meta, Button link) {
            this(new VBox(4, name, meta), name, meta, link);
        }
        private SourceCell(VBox text, Label name, Label meta, Button link) {
            super(row(5, text, link)); this.name = name; this.meta = meta;
            HBox.setHgrow(text, Priority.ALWAYS);
            text.setMinWidth(0); text.setAlignment(Pos.CENTER_LEFT);
            style(link, "small", "flat", "nc-link"); link.setMinWidth(USE_PREF_SIZE);
            link.setOnAction(e -> { if (!isEmpty()) visit(getItem()); });
            var menu = new ContextMenu(
                    item("打开牛客原帖", () -> { if (!isEmpty()) visit(getItem()); }),
                    item("复制链接", () -> { if (!isEmpty()) copyText(getItem().report().url()); }));
            link.setContextMenu(menu); setContextMenu(menu);
            setOnMouseClicked(e -> {
                if (!isEmpty() && e.getButton() == MouseButton.PRIMARY && e.getClickCount() == 2
                        && !link.isHover()) visit(getItem());
            });
        }
        @Override void paint(Evidence example) {
            var p = example.report();
            name.setText(p.description());
            String where = example.lines().isEmpty() ? bank.tasksFor(p).size() + " 题" : example.mode() + "  ·  " + example.lines() + " 行";
            meta.setText(p.date() + "   " + p.id() + "   " + where);
            String topics = String.join("、", bank.tasksFor(p));
            setAccessibleText(name.getText() + "，" + meta.getText());
            hint(this, p.description() + "\n" + meta.getText() + "\n" + (topics.isBlank() ? p.note() : topics)
                    + "\n" + p.note() + "\n" + p.url() + "\n单击原帖打开，右键可复制链接");
        }
    }
}
