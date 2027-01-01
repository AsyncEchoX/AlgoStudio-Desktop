package cn.algostudio.desktop;

import cn.algostudio.library.CodeTop;
import javafx.application.Platform;
import javafx.geometry.Pos;
import javafx.scene.control.*;
import javafx.scene.input.*;
import javafx.scene.layout.*;
import java.util.*;
import java.util.concurrent.CompletableFuture;

import static cn.algostudio.desktop.CompanyRanking.*;
import static cn.algostudio.desktop.Fx.*;
import static cn.algostudio.desktop.NowcoderView.cellLabel;

/** Membership, order and frequency in the first tab come only from CodeTop's company filter. */
final class CompanyView extends BorderPane {
    private final AlgoStudio app;
    private final CompanyRanking rankings;
    private final CompletableFuture<NowcoderBank> bank;
    private final BorderPane table = new BorderPane();
    private final BorderPane side = style(new BorderPane(), "nc-sidebar");
    private final ListView<Company> names = id(new ListView<>(), "ct-companies");
    private final ListView<Ranked> questions = id(new ListView<>(), "ct-ranked");
    private final TextField nameFilter = id(new TextField(), "ct-company-search");
    private final TextField search = id(new TextField(), "ct-task-search");
    private final ComboBox<String> difficulty;
    private final ComboBox<String> scope;
    private final Label title = id(label("", "subtitle"), "ct-company");
    private final Label summary = id(label("", "muted", "small"), "ct-coverage");
    private final Label count = label("", "muted", "small");
    private final Label date = label("", "muted", "small");
    private final VBox detail = style(new VBox(11), "ct-detail");
    private final ScrollPane scroll = Fx.scroll(detail);
    private final SplitPane columns;
    private final Button rankMode = id(btn("CodeTop 公司榜", () -> page(false), "small"), "ct-tab");
    private final Button handMode = id(btn("牛客面经题", () -> page(true), "small"), "nc-tab");
    private final Button source = id(action("link", "来源", this::openSite, "small", "flat"), "ct-site");
    private final List<String> levels = List.of("全部难度", "简单", "中等", "困难");
    private static final List<String> FILTERS = List.of("全部题目", "本公司前 50", "本公司前 100", "我的收藏");
    private boolean updating;
    private Company selected;
    private boolean hand;
    NowcoderView nowcoder;

    CompanyView(AlgoStudio app, CompanyRanking rankings) {
        this.app = app;
        this.rankings = rankings;
        // Parse and validate the reports in the background only after opening this section.
        bank = CompletableFuture.supplyAsync(NowcoderBank::load, app.workers);
        getStyleClass().add("nowcoder");
        getStylesheets().add(Objects.requireNonNull(getClass().getResource("/nowcoder.css")).toExternalForm());
        setMinSize(0, 0);
        setTop(style(row(7, rankMode, handMode, spacer(), date, source), "ct-tabs"));
        hint(rankMode, "以 CodeTop 公司筛选结果为准，保留原始排名和频度");
        hint(handMode, "牛客面经的编程、智力、读代码与专项问答，按独立原帖计数");
        hint(source, "打开 CodeTop 官网，在公司筛选中选择对应名称");
        nameFilter.setPromptText("搜索公司");
        nameFilter.setMinWidth(10); HBox.setHgrow(nameFilter, Priority.ALWAYS);
        search.setPromptText("题名、分类、题号或 #名次");
        search.setMinWidth(60); HBox.setHgrow(search, Priority.ALWAYS);
        difficulty = id(combo(levels, levels.getFirst(), v -> refresh()), "ct-level");
        scope = id(combo(FILTERS, FILTERS.getFirst(), v -> refresh()), "ct-scope");
        difficulty.setPrefWidth(103); scope.setPrefWidth(117);
        var reset = id(icon("reset", "清除题目筛选", this::resetSearch), "ct-clear");
        var clearCompany = btn("清除", nameFilter::clear, "flat", "small");
        clearCompany.visibleProperty().bind(nameFilter.textProperty().isNotEmpty());
        clearCompany.managedProperty().bind(clearCompany.visibleProperty());
        side.setTop(style(new VBox(9, row(5, label("公司", "bold"), spacer(),
                label(rankings.companies().size() + " 家", "muted", "small")), row(3, nameFilter, clearCompany)), "nc-padding"));
        side.setCenter(names);
        side.setBottom(style(row(5, label("公司名", "muted", "small"), spacer(),
                label("收录题数", "muted", "small")), "nc-padding"));
        side.setMinWidth(158); side.setPrefWidth(205);
        names.setCellFactory(v -> new CompanyCell());
        questions.setCellFactory(v -> new RankingCell());
        names.setFixedCellSize(37); questions.setFixedCellSize(61);
        names.setMinSize(0, 0); questions.setMinSize(0, 0);
        names.setPlaceholder(label("没有匹配的公司", "muted"));
        questions.setPlaceholder(para("没有匹配的题目\n请更换筛选条件", "muted"));
        names.getSelectionModel().selectedItemProperty().addListener((o,a,b) -> {
            if (!updating && b != null) selectCompany(b, "");
        });
        questions.getSelectionModel().selectedItemProperty().addListener((o,a,b) -> {
            if (!updating) showQuestion(b);
        });
        questions.setOnKeyPressed(e -> {
            if (e.getCode() == KeyCode.ENTER) {
                open(questions.getSelectionModel().getSelectedItem()); e.consume();
            }
        });
        nameFilter.textProperty().addListener((o,a,b) -> { if (!updating) filterCompanies(); });
        var wait = debounce(100, this::refresh);
        search.textProperty().addListener((o,a,b) -> { if (!updating) wait.playFromStart(); });
        search.setOnAction(e -> { wait.stop(); refresh(); questions.requestFocus(); });
        var left = style(new BorderPane(questions), "nc-question-list");
        left.setTop(style(row(5, count, spacer(), label("公司频次 ↓", "muted", "small")), "nc-list-header"));
        left.setMinSize(223, 0);
        scroll.setMinSize(258, 0); style(scroll, "ct-scroll");
        columns = id(new SplitPane(left, scroll), "ct-columns");
        columns.setMinSize(0, 0);
        columns.setDividerPositions(app.position("ct-companies", .48));
        columns.getDividers().getFirst().positionProperty().addListener((o,a,b) -> {
            if (columns.getWidth() > 645) app.savePosition("ct-companies", b.doubleValue());
        });
        var details = new BorderPane(columns);
        details.setMinSize(0, 0);
        details.setTop(style(new VBox(9, row(10, title, summary), row(7, search, difficulty, scope, reset)), "nc-heading"));
        table.setLeft(side); table.setCenter(details); table.setMinSize(0, 0);
        widthProperty().addListener((o,a,b) -> side.setPrefWidth(Math.clamp(b.doubleValue() * .17, 176, 238)));
        String last = app.store.get("ct-companies", "company");
        selected = rankings.companies().stream().filter(c -> c.name().equals(last))
                .findFirst().orElse(rankings.companies().getFirst());
        filterCompanies();
        mode(false);
    }

    String source() { return hand ? "牛客  ·  2024–2026" : "CodeTop  ·  " + DATE; }
    String count() {
        return hand ? String.format(Locale.US, "%,d 篇面经", nowcoder.size())
                : rankings.companies().size() + " 家公司  ·  " + rankings.questionCount() + " 道不同题";
    }
    String countHint() {
        return hand ? "同篇同题只计一次，按全样本判断是否新增讲解。"
                : "同一题可出现在多个公司榜。各榜频度与总榜快照相互独立。";
    }
    private void openSite() { app.openWeb("https://codetop.cc/home", "CodeTop"); }
    private void page(boolean reports) {
        if (!reports) cancelPending();
        if (reports && nowcoder == null) {
            if (!bank.isDone()) {
                handMode.setText("正在载入面经…");
                handMode.setDisable(true);
                bank.whenCompleteAsync((loaded, error) -> {
                    if (!handMode.isDisable()) return;
                    cancelPending();
                    page(true);
                }, Platform::runLater);
                return;
            }
            try { nowcoder = new NowcoderView(app, bank.join()); }
            catch (RuntimeException e) { app.toast("面经数据无法载入。"+clean(e)); return; }
        }
        mode(reports);
        app.updateFooter();
    }
    private void cancelPending() {
        handMode.setText("牛客面经题");
        handMode.setDisable(false);
    }
    private void mode(boolean reports) {
        if (hand && !reports) nowcoder.suspend();
        hand = reports;
        rankMode.getStyleClass().removeAll("primary"); handMode.getStyleClass().removeAll("primary");
        (hand ? handMode : rankMode).getStyleClass().add("primary");
        show(source, !hand);
        date.setText(hand ? "按原帖计数  ·  2024–2026" : "公司榜快照  ·  " + DATE);
        setCenter(hand ? nowcoder : table);
        if (hand) nowcoder.reveal();
    }
    private void filterCompanies() {
        var visible = rankings.companies().stream().filter(c -> c.matches(nameFilter.getText())).toList();
        var next = visible.contains(selected) ? selected : visible.isEmpty() ? null : visible.getFirst();
        updating = true;
        names.getItems().setAll(visible);
        if (next != null) { names.getSelectionModel().select(next); names.scrollTo(next); }
        else names.getSelectionModel().clearSelection();
        updating = false;
        selectCompany(next, selected == next ? selectedKey() : "");
    }
    private String selectedKey() {
        var row = questions.getSelectionModel().getSelectedItem();
        return row == null ? "" : row.problem().key();
    }
    private void selectCompany(Company next, String key) {
        selected = next;
        title.setText(next == null ? "无匹配公司" : next.name());
        if (next == null) summary.setText("请清空左侧搜索或更换关键词");
        else {
            summary.setText(next.rows().size() + " 题   ·   简单 " + next.count(1)
                    + "    中等 " + next.count(2) + "    困难 " + next.count(3));
            app.store.put("ct-companies", "company", next.name());
        }
        render(key);
    }
    private void resetSearch() {
        updating = true;
        difficulty.setValue(levels.getFirst()); scope.setValue(FILTERS.getFirst()); search.clear();
        updating = false;
        refresh();
    }
    private void refresh() { if (!updating) render(selectedKey()); }
    private boolean favorite(Ranked row) { return app.store.flag("ct-company-stars", row.problem().key()); }
    private void render(String key) {
        int level = levels.indexOf(difficulty.getValue());
        int group = FILTERS.indexOf(scope.getValue());
        String keyword = search.getText();
        List<Ranked> rows = selected == null ? List.of() : selected.rows().stream()
                .filter(r -> level == 0 || r.problem().difficulty() == level)
                .filter(r -> switch (group) {
                    case 1 -> r.rank() <= 50;
                    case 2 -> r.rank() <= 100;
                    case 3 -> favorite(r);
                    default -> true;
                }).filter(r -> r.matches(keyword)).toList();
        updating = true;
        questions.getItems().setAll(rows);
        var pick = rows.stream().filter(r -> r.problem().key().equals(key)).findFirst()
                .orElse(rows.isEmpty() ? null : rows.getFirst());
        if (pick == null) questions.getSelectionModel().clearSelection();
        else {
            questions.getSelectionModel().select(pick);
            questions.scrollTo(pick);
        }
        updating = false;
        count.setText("公司排名  ·  " + rows.size() + " 题");
        showQuestion(pick);
    }
    private void showQuestion(Ranked r) {
        scroll.setVvalue(0);
        if (r == null) {
            detail.getChildren().setAll(para("选中公司和题目后，这里会显示解法和公司频度。", "muted"));
            return;
        }
        var q = r.problem();
        var studied = app.store.mastery(q.lessonId());
        String progress = studied == 0 ? "" : "   ·   " + cn.algostudio.storage.Store.LEVELS.get(studied);
        var name = id(para(q.title(), "nc-detail-title"), "ct-title");
        var stats = id(para(r.company() + "  ·  第 " + r.rank() + " 名  ·  " + r.frequency() + " 次",
                "green", "bold"), "ct-frequency");
        var start = id(action("book", "打开最优解", () -> open(r), "primary", "small"), "ct-open");
        var more = new MenuButton("解法 " + q.methods().size());
        style(more, "small"); more.setMinWidth(USE_PREF_SIZE);
        for (var m : q.methods()) {
            more.getItems().add(item((q.preferred(m.id()) ? "最优解 · " : "") + m.name(), () -> app.open(m.lesson())));
        }
        var star = id(btn(favorite(r) ? "已收藏" : "收藏", () -> {
            app.store.put("ct-company-stars", q.key(), !favorite(r)); refresh();
        }, "small"), "ct-star");
        hint(star, "公司榜收藏按题号记录，在不同公司的同一道题间共用。");
        var actions = row(6, start, more, star);
        var fields = para(q.key() + "  ·  " + q.level() + "  ·  " + q.category() + progress, "small", "muted");
        fields.setMinWidth(0);
        var link = id(app.problem(q.lesson()), "ct-leetcode");
        link.setText("力扣");
        link.setMinWidth(USE_PREF_SIZE);
        var compared = rankings.across(q.key());
        var links = new VBox(3);
        for (var other : compared) links.getChildren().add(bar(other, compared.getFirst().frequency(), other == r));
        var method = new VBox(5, para("最优解  ·  " + q.method(), "bold"), para(q.rationale(), "prose", "muted"));
        var related = new VBox(6, label("公司频度对照  ·  " + compared.size() + " 家", "bold"), links);
        String note = "全榜第 " + q.rank() + " 名，" + q.frequency() + " 次（" + CodeTop.DATE + "）。公司榜按 " + DATE + " 各公司筛选结果独立排序。";
        detail.getChildren().setAll(name, stats, row(5, fields, spacer(), link), actions, method, new Separator(), related,
                para(note, "small", "muted"));
    }
    private HBox bar(Ranked r, int max, boolean active) {
        var label = btn(r.company(), () -> compare(r), "flat", "small", "ct-company-link");
        label.setAlignment(Pos.CENTER_LEFT); label.setMinWidth(67); label.setPrefWidth(76);
        hint(label, "切到 " + r.company() + " 的第 " + r.rank() + " 名");
        var chart = style(new ProgressBar((double)r.frequency()/max), "ct-frequency-bar");
        chart.setMaxWidth(Double.MAX_VALUE); chart.setMinWidth(14);
        chart.setAccessibleText(r.company() + " " + r.frequency() + " 次");
        HBox.setHgrow(chart, Priority.ALWAYS);
        var number = label(r.frequency() + " 次", "small");
        number.setMinWidth(49); number.setAlignment(Pos.CENTER_RIGHT);
        var rank = label("#" + r.rank(), "small", "muted");
        rank.setMinWidth(43); rank.setAlignment(Pos.CENTER_RIGHT);
        var bar = row(6, label, chart, rank, number);
        if (active) style(bar, "ct-highlight");
        return bar;
    }
    private void compare(Ranked target) {
        updating = true;
        nameFilter.clear(); search.clear(); difficulty.setValue(levels.getFirst()); scope.setValue(FILTERS.getFirst());
        var destination = rankings.companies().stream().filter(x -> x.name().equals(target.company())).findFirst().orElseThrow();
        names.getItems().setAll(rankings.companies());
        names.getSelectionModel().select(destination); names.scrollTo(destination);
        updating = false;
        selectCompany(destination, target.problem().key());
    }
    private void open(Ranked r) { if (r != null) app.open(r.problem().lesson()); }
    void resetLayout() {
        table.setLeft(side); columns.setDividerPositions(.48);
        if (nowcoder != null) nowcoder.resetLayout();
    }
    void toggleSidebar() {
        if (hand) nowcoder.toggleSidebar();
        else table.setLeft(table.getLeft() == null ? side : null);
    }
    void reveal() {
        if (hand) nowcoder.reveal();
        else showQuestion(questions.getSelectionModel().getSelectedItem());
    }
    void suspend() {
        cancelPending();
        if (nowcoder != null) nowcoder.suspend();
    }
    void theme() { if (nowcoder != null) nowcoder.theme(); }
    void find() {
        if (hand) nowcoder.find();
        else { search.requestFocus(); search.selectAll(); }
    }
    void keys(KeyEvent e) {
        if (hand) nowcoder.keys(e);
        else if (e.isControlDown() && e.getCode() == KeyCode.ENTER) open(questions.getSelectionModel().getSelectedItem());
    }
    void export() {
        if (hand) nowcoder.export();
        else app.toast("打开所选解法后，可导出该语言的代码。");
    }

    private static final class CompanyCell extends NowcoderView.Row<Company> {
        private final Label name, total;
        CompanyCell() { this(cellLabel("nc-row-title"), cellLabel("muted", "small")); }
        private CompanyCell(Label n, Label size) {
            super(row(5, n, size)); name = n; total = size;
            total.setMinWidth(USE_PREF_SIZE); HBox.setHgrow(total, Priority.NEVER);
        }
        @Override void paint(Company c) {
            name.setText(c.name()); total.setText(String.valueOf(c.rows().size()));
            setAccessibleText(c.name() + "，" + c.rows().size() + " 题");
        }
    }

    private final class RankingCell extends NowcoderView.Row<Ranked> {
        private final Label order, name, info, total;
        RankingCell() { this(cellLabel("muted", "small"), cellLabel("nc-row-title", "bold"),
                cellLabel("muted", "small"), cellLabel("green", "bold")); }
        private RankingCell(Label rank, Label title, Label description, Label value) {
            this(new VBox(5, title, description), rank, title, description, value);
        }
        private RankingCell(VBox block, Label rank, Label title, Label description, Label value) {
            super(row(8, rank, block, value));
            order = rank; name = title; info = description; total = value;
            block.setMinWidth(0); block.setAlignment(Pos.CENTER_LEFT); HBox.setHgrow(block, Priority.ALWAYS);
            order.setMinWidth(33); order.setMaxWidth(33); order.setAlignment(Pos.CENTER_RIGHT);
            total.setMinWidth(USE_PREF_SIZE); HBox.setHgrow(total, Priority.NEVER);
            setOnMouseClicked(e -> {
                if (!isEmpty() && e.getButton() == MouseButton.PRIMARY && e.getClickCount() == 2) open(getItem());
            });
        }
        @Override void paint(Ranked r) {
            order.setText("#" + r.rank());
            var t = r.problem();
            name.setText((favorite(r) ? "★  " : "") + t.title());
            info.setText(t.key() + "  ·  " + t.level() + "  ·  " + t.category());
            total.setText(r.frequency() + " 次");
            setAccessibleText(name.getText() + "，" + r.company() + "第 " + r.rank() + " 名，" + r.frequency() + " 次");
            hint(this, getAccessibleText() + "\n" + info.getText() + "\n双击打开最优解");
        }
    }
}
