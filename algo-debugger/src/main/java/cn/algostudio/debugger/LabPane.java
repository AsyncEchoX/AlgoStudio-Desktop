package cn.algostudio.debugger;

import cn.algostudio.core.Language;
import cn.algostudio.core.PlaybackRates;
import javafx.animation.Animation;
import javafx.animation.KeyFrame;
import javafx.animation.Timeline;
import javafx.application.Platform;
import javafx.geometry.Orientation;
import javafx.geometry.Pos;
import javafx.scene.Node;
import javafx.scene.control.*;
import javafx.scene.input.MouseEvent;
import javafx.scene.layout.*;

import java.time.LocalTime;
import java.time.format.DateTimeFormatter;
import java.util.*;
import java.util.function.Consumer;

/** Free-code laboratory. Only the latest live suspension can advance an actual process. */
public final class LabPane extends BorderPane implements AutoCloseable {
    private enum Phase { IDLE, RUNNING, PAUSED, STOPPING }
    private record Draft(String source, String input, Set<Integer> stops) {}
    private record RunEntry(String stamp, String source, String input, boolean debug, JvmRun.Outcome result) {
        @Override public String toString() {
            return stamp + "    " + (debug ? "调试" : "运行") + "    " + result.message().lines().findFirst().orElse("");
        }
    }
    private static final int MAX_HISTORY = 24, MAX_STOPS = 120, MAX_AUTO_STEPS = 600;
    private record Speed(double factor) {
        @Override public String toString() {
            return PlaybackRates.label(factor);
        }
    }
    static final String EXAMPLE = """
            import java.io.*;
            import java.util.*;

            public class Main {
                static int lowerBound(int[] a, int target) {
                    int left = 0, right = a.length;
                    while (left < right) {
                        int mid = left + (right - left) / 2;
                        if (a[mid] < target) left = mid + 1;
                        else right = mid;
                    }
                    return left;
                }

                public static void main(String[] args) throws IOException {
                    // 输入 n、target，再输入一行 n 个升序整数
                    BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
                    StringTokenizer t = new StringTokenizer(in.readLine());
                    int n = Integer.parseInt(t.nextToken());
                    int target = Integer.parseInt(t.nextToken());
                    int[] a = new int[n];
                    t = new StringTokenizer(in.readLine());
                    for (int i = 0; i < n; i++) a[i] = Integer.parseInt(t.nextToken());

                    int pos = lowerBound(a, target);
                    PrintWriter out = new PrintWriter(System.out);
                    out.println(pos);
                    out.flush();
                }
            }
            """;

    static final String CPP_EXAMPLE = """
            #include <iostream>
            #include <vector>

            int lowerBound(const std::vector<int>& a, int target) {
                int left = 0, right = static_cast<int>(a.size());
                while (left < right) {
                    int mid = left + (right - left) / 2;
                    if (a[mid] < target) left = mid + 1;
                    else right = mid;
                }
                return left;
            }

            int main() {
                // 输入 n、target，再输入 n 个升序整数
                int n, target;
                if (!(std::cin >> n >> target) || n < 0) return 1;
                std::vector<int> a(n);
                for (int& value : a) std::cin >> value;
                int pos = lowerBound(a, target);
                std::cout << pos << std::endl;
                return 0;
            }
            """;

    static final String PYTHON_EXAMPLE = """
            def lower_bound(a, target):
                # 在左闭右开的区间里找第一个不小于 target 的位置
                left, right = 0, len(a)
                while left < right:
                    mid = (left + right) // 2
                    if a[mid] < target:
                        left = mid + 1
                    else:
                        right = mid
                return left


            if __name__ == "__main__":
                # 输入 n、target，再输入一行 n 个升序整数
                n, target = map(int, input().split())
                a = list(map(int, input().split()))
                if len(a) != n:
                    raise ValueError("数组长度应为 n")
                print(lower_bound(a, target))
            """;

    private static final String SAMPLE_INPUT = "7 2\n1 2 2 2 4 6 8\n";
    private final Map<Language, Draft> drafts = new EnumMap<>(Language.class);
    private final Map<Language, List<RunEntry>> runs = new EnumMap<>(Language.class);
    private Language language = Language.JAVA;
    private final Label caution = new Label();
    private final Label limits = new Label();

    private final JavaEditor editor = new JavaEditor();
    private final InspectorPane inspector = new InspectorPane(this::highlightFrame);
    private final AnimationClock clock = new AnimationClock(this, this::advanceAnimation, this::animationHidden);
    private final Button animate = action("逐行动画", "自动进入用户函数并逐行执行。再次点击暂停。", this::toggleAnimation);
    private final ComboBox<Speed> speed = new ComboBox<>();
    private final Slider timeline = new Slider(0, 1, 0);
    private final Button nextBreakpoint = action("下个断点", "按当前设置查找下一条断点记录，找不到时定位到最后一帧", this::nextBreakpoint);
    private final int autoBudget;
    private int autoSteps;
    private boolean syncing;
    private final TextArea input = new TextArea(SAMPLE_INPUT);
    private final OutputPane console = new OutputPane("这里显示标准输出、编译错误和运行时错误。");
    private final OutputPane oldOutput = new OutputPane("选择记录查看输出");
    private final Label status = new Label("就绪");
    private final Label cursor = new Label();
    private final Label stops = new Label();
    private final Label mode = new Label("Java 21");
    private final Tab consoleTab = tab("控制台", console);
    private final TabPane terminal = new TabPane();
    private final ListView<RunEntry> pastRuns = new ListView<>();
    private final List<DebugSnapshot> snapshots = new ArrayList<>();
    private final Button runButton = action("运行", "执行 Java 代码 · Ctrl + Enter", this::run);
    private final Button debugButton = action("调试", "有断点时运行至断点，无断点时停在 main 首行", this::debug);
    private final Button stopButton = action("停止", "强制终止正在编译或运行的子进程", this::stop);
    private final Button over = action("单步 F8", "执行本行，越过函数调用", this::stepOver);
    private final Button into = action("进入 F7", "进入用户代码中的函数", this::stepInto);
    private final Button out = action("跳出 ⇧F8", "执行至当前函数返回", this::stepOut);
    private final Button resume = action("继续 F9", "继续真实 JVM，直到断点或程序结束", this::resume);
    private final Button older = action("上一帧", "查看上一次记录的暂停，不改变 JVM", this::showPrevious);
    private final Button newer = action("下一帧", "查看下一次记录的暂停", () -> seekIndex(this.position + 1));
    private final Button live = action("回到现场", "回到最近暂停的 JVM，恢复单步调试", this::showLatest);
    private final Button restore = action("载入源码和输入", "把选中的记录载入编辑器，替换当前内容", this::restore);
    private final Button clear = action("清空断点", "移除全部源码断点", () -> editor.setBreakpoints(Set.of()));
    private Phase phase = Phase.IDLE;
    private long generation;
    private int position = -1;
    private ProgramDebug debug;
    private ProgramRun ordinary;
    private String finalMessage = "";
    private String finalConsole = "";
    private Consumer<String> inputChanged = ignored -> {};
    private Consumer<Set<Integer>> breakpointChanged = ignored -> {};
    private final Timeline outputUpdates = new Timeline(new KeyFrame(javafx.util.Duration.millis(140), event -> streamOutput()));
    private boolean closed;

    public LabPane() {
        this(MAX_AUTO_STEPS);
    }

    LabPane(int autoBudget) {
        if (autoBudget < 1) throw new IllegalArgumentException("自动步数必须为正数");
        this.autoBudget = autoBudget;
        drafts.put(Language.JAVA, new Draft(EXAMPLE, SAMPLE_INPUT, Set.of()));
        drafts.put(Language.CPP, new Draft(CPP_EXAMPLE, SAMPLE_INPUT, Set.of()));
        drafts.put(Language.PYTHON, new Draft(PYTHON_EXAMPLE, SAMPLE_INPUT, Set.of()));
        setMinSize(0, 0);
        outputUpdates.setCycleCount(Animation.INDEFINITE);
        getStyleClass().add("java-lab");
        getStylesheets().add(Objects.requireNonNull(LabPane.class.getResource("lab.css")).toExternalForm());
        runButton.getStyleClass().add("jdi-primary");
        stopButton.getStyleClass().add("jdi-stop");
        animate.getStyleClass().add("jdi-animate");
        speed.getStyleClass().add("jdi-speed");
        speed.setPrefWidth(83);
        speed.setAccessibleText("逐行动画与历史播放速度");
        speed.setTooltip(new Tooltip("逐行动画与历史播放速度，1× 每帧停留 0.8 秒"));
        for (double rate : PlaybackRates.VALUES) speed.getItems().add(new Speed(rate));
        speed.valueProperty().addListener((obs, old, rate) -> {
            if (rate == null) return;
            clock.speed(rate.factor());
            inspector.setFrameInterval(clock.interval());
        });
        setAnimationSpeed(1);
        inspector.onInspect(this::pauseAnimation);
        var tools = new FlowPane(5, 4, runButton, debugButton, animate, speed, stopButton, separator(),
                into, over, out, resume, separator(), clear, stops);
        tools.getStyleClass().add("jdi-tools");
        tools.setAlignment(Pos.CENTER_LEFT);
        caution.getStyleClass().add("jdi-caution");
        caution.setWrapText(true);
        limits.getStyleClass().add("jdi-hint");
        limits.setWrapText(true);
        var notice = new FlowPane(13, 2, caution, limits);
        notice.getStyleClass().add("jdi-notice");
        setTop(new VBox(tools, notice));

        input.setMinSize(0, 0);
        input.setPrefRowCount(4);
        input.setPromptText("每次运行都会把此处文本写入标准输入，然后发送 EOF。");
        input.textProperty().addListener((obs, old, text) -> inputChanged.accept(text));
        console.getStyleClass().add("jdi-console");
        pastRuns.setPlaceholder(new Label("本次会话还没有运行记录"));
        pastRuns.getSelectionModel().selectedItemProperty().addListener((obs, old, entry) -> {
            if (entry == null) oldOutput.clear();
            else oldOutput.show(renderResult(entry.result()), false);
            refresh();
        });
        var replay = new BorderPane(oldOutput);
        replay.setTop(restore);
        var records = new SplitPane(pastRuns, replay);
        records.setDividerPositions(.43);
        terminal.getTabs().addAll(tab("标准输入", input), consoleTab, tab("运行记录", records));
        terminal.setMinSize(0, 75);
        var left = new SplitPane(editor, terminal);
        left.setOrientation(Orientation.VERTICAL);
        left.setDividerPositions(.70);
        left.setMinSize(260, 100);
        var workspace = new SplitPane(left, inspector);
        workspace.setDividerPositions(.57);
        setCenter(workspace);

        status.setMinWidth(20);
        status.setMaxWidth(Double.MAX_VALUE);
        HBox.setHgrow(status, Priority.ALWAYS);
        mode.getStyleClass().add("jdi-mode");
        timeline.getStyleClass().add("jdi-timeline");
        timeline.setAccessibleText("已记录的调试快照");
        timeline.setTooltip(new Tooltip("拖动回看源码、变量、图和当时的输出。不会执行程序。"));
        timeline.setMinWidth(70);
        timeline.setPrefWidth(220);
        timeline.setMaxWidth(400);
        timeline.setBlockIncrement(1);
        timeline.setMajorTickUnit(1);
        timeline.setMinorTickCount(0);
        timeline.addEventFilter(MouseEvent.MOUSE_PRESSED, e -> pauseAnimation());
        timeline.valueProperty().addListener((obs, old, value) -> {
            if (!syncing) seekHistory((int)Math.round(value.doubleValue()));
        });
        HBox.setHgrow(timeline, Priority.SOMETIMES);
        nextBreakpoint.getStyleClass().add("jdi-next-break");
        var bar = new HBox(6, mode, status, older, timeline, cursor, newer, nextBreakpoint, live);
        for (Control c : List.of(mode, older, cursor, newer, nextBreakpoint, live)) c.setMinWidth(USE_PREF_SIZE);
        bar.getStyleClass().add("jdi-footer");
        bar.setAlignment(Pos.CENTER_LEFT);
        setBottom(bar);
        editor.allowReplaceWhen(() -> !closed && phase == Phase.IDLE);
        editor.onEdit(this::edited);
        editor.onBreakpoints(lines -> {
            if (debug != null) debug.setBreakpoints(lines);
            showStops();
            breakpointChanged.accept(lines);
        });
        editor.setCode(EXAMPLE);
        languageLabels();
        showStops();
        refresh();
    }

    public JavaEditor editor() { return editor; }
    public Language language() { return language; }
    public boolean isCpp() { return language == Language.CPP; }
    public String source(boolean languageCpp) { return source(Language.of(languageCpp)); }
    public String stdin(boolean languageCpp) { return stdin(Language.of(languageCpp)); }
    public Set<Integer> breakpoint(boolean languageCpp) { return breakpoint(Language.of(languageCpp)); }
    public String source(Language selected) { return language == selected ? editor.getCode() : drafts.get(selected).source(); }
    public String stdin(Language selected) { return language == selected ? stdin() : drafts.get(selected).input(); }
    public Set<Integer> breakpoint(Language selected) {
        return language == selected ? editor.breakpoints() : drafts.get(selected).stops();
    }
    public void onBreakpointChange(Consumer<Set<Integer>> listener) {
        breakpointChanged = Objects.requireNonNull(listener);
    }
    public void setDraft(boolean languageCpp, String source, String input) {
        setDraft(languageCpp, source, input, Set.of());
    }
    public void setDraft(boolean languageCpp, String source, String input, Set<Integer> stops) {
        setDraft(Language.of(languageCpp), source, input, stops);
    }
    public void setDraft(Language selected, String source, String input) {
        setDraft(selected, source, input, Set.of());
    }
    public void setDraft(Language selected, String source, String input, Set<Integer> stops) {
        if (closed) return;
        String text = Objects.requireNonNullElse(source, source(selected));
        int lines = 1 + (int) text.chars().filter(c -> c == '\n').count();
        var valid = new TreeSet<Integer>();
        if (stops != null) for (var line : stops) if (line != null && line >= 1 && line <= lines) valid.add(line);
        var next = new Draft(text, Objects.requireNonNullElse(input, stdin(selected)), Set.copyOf(valid));
        drafts.put(selected, next);
        if (language == selected) {
            open(next.source());
            editor.setBreakpoints(next.stops());
            setStdin(next.input());
        }
    }
    public void setCpp(boolean enabled) { setLanguage(Language.of(enabled)); }
    public void setLanguage(Language selected) {
        Objects.requireNonNull(selected);
        if (closed || selected == language) return;
        drafts.put(language, new Draft(editor.getCode(), stdin(), editor.breakpoints()));
        runs.put(language, List.copyOf(pastRuns.getItems()));
        abandon();
        language = selected;
        Draft draft = drafts.get(language);
        editor.setLanguage(language);
        languageLabels();
        open(draft.source());
        editor.setBreakpoints(draft.stops());
        setStdin(draft.input());
        pastRuns.getItems().setAll(runs.getOrDefault(language, List.of()));
        if (!pastRuns.getItems().isEmpty()) pastRuns.getSelectionModel().selectFirst();
        refresh();
    }

    private void languageLabels() {
        String process = language == Language.JAVA ? "子 JVM" : language.label() + " 子进程";
        caution.setText("只运行可信的本地代码。" + process + "仍能访问文件和网络，并非安全沙箱。");
        limits.setText((language == Language.JAVA ? "堆 96 MiB" : "内存 256 MiB") + "    输出 64 KiB    运行 6 秒    调试每段 12 秒");
        runButton.setTooltip(new Tooltip("执行 " + language.display() + " 代码 · Ctrl + Enter"));
        debugButton.setTooltip(new Tooltip(language == Language.PYTHON ?
                "调试脚本主线程。有断点时运行至断点，无断点时停在首个可执行行。" :
                "有断点时运行至断点，无断点时停在 main 首行"));
        resume.setTooltip(new Tooltip("继续真实进程，直到断点或程序结束"));
        live.setTooltip(new Tooltip("回到最近暂停的执行现场，恢复单步调试"));
        animate.setTooltip(new Tooltip("按源码行自动进入用户函数，命中断点时暂停"));
        older.setTooltip(new Tooltip("回看已记录的暂停，不改变执行现场"));
    }
    public String stdin() { return input.getText(); }
    public void onInputChange(Consumer<String> listener) { inputChanged = Objects.requireNonNull(listener); }
    public void setStdin(String text) {
        if (!closed && phase == Phase.IDLE) input.setText(Objects.requireNonNullElse(text, ""));
    }
    public void setLight(boolean light) {
        editor.setLight(light);
        inspector.setLight(light);
        getStyleClass().remove("lab-day");
        if (light) getStyleClass().add("lab-day");
    }
    public void setReduced(boolean reduced) { editor.setReduced(reduced); inspector.setReduced(reduced); }
    private void highlightFrame(int line) { editor.highlight(line, clock.interval()); }
    public void setFontSize(int size) {
        editor.setFontSize(size);
        String style = "-fx-font-family:'Consolas'; -fx-font-size:" + Math.clamp(size, 10, 32) + "px;";
        input.setStyle(style);
        console.setTextStyle(style);
        oldOutput.setTextStyle(style);
    }
    public boolean isPaused() { return phase == Phase.PAUSED; }
    public boolean isRunning() { return phase != Phase.IDLE; }
    public boolean viewingHistory() { return !snapshots.isEmpty() && (phase == Phase.IDLE || !atLatest()); }
    public String output() { return console.getText(); }
    public int historySize() { return snapshots.size(); }
    public int runCount() { return pastRuns.getItems().size(); }
    Optional<ProcessHandle> childHandle() {
        return ordinary != null ? ordinary.childHandle() : debug != null ? debug.childHandle() : Optional.empty();
    }
    public void showPrevious() { seekIndex(position - 1); }
    public void showLatest() { seekIndex(snapshots.size() - 1); }
    public boolean isAnimating() { return clock.active(); }
    public void setAnimationSpeed(double factor) {
        if (!Double.isFinite(factor) || factor <= 0) throw new IllegalArgumentException("速度必须为正数");
        speed.getItems().stream().min(Comparator.comparingDouble(s -> Math.abs(s.factor() - factor))).ifPresent(speed::setValue);
    }
    public void seekHistory(int snapshotNumber) {
        if (snapshots.isEmpty()) return;
        int target = Math.clamp(snapshotNumber, snapshots.getFirst().number(), snapshots.getLast().number());
        seekIndex(target - snapshots.getFirst().number());
    }
    public void nextBreakpoint() {
        if (snapshots.isEmpty() || atLatest()) return;
        var current = editor.breakpoints();
        for (int i = position + 1; i < snapshots.size(); i++) {
            if (current.contains(snapshots.get(i).line())) { seekIndex(i); return; }
        }
        showLatest();
    }
    private void seekIndex(int index) {
        if (phase != Phase.PAUSED && phase != Phase.IDLE) return;
        pauseAnimation();
        if (index != position) display(index, false);
    }
    public void open(String source) {
        if (closed) return;
        abandon();
        resetHistory();
        editor.setCode(source);
        editor.setBreakpoints(Set.of());
        console.clear();
        terminal.getSelectionModel().select(0);
        status("已载入源码。点击行号设置断点。");
        refresh();
    }
    public void run() { start(false); }
    public void debug() { start(true); }
    public void stepInto() { dispatch(DebugSession.Command.INTO); }
    public void stepOver() { dispatch(DebugSession.Command.OVER); }
    public void stepOut() { dispatch(DebugSession.Command.OUT); }
    public void resume() { dispatch(DebugSession.Command.CONTINUE); }

    private void toggleAnimation() {
        if (isAnimating()) pauseAnimation();
        else playAnimation();
    }

    /** At a live suspension advance the debugger. Earlier records always play read-only. */
    public void playAnimation() {
        if (closed || clock.active() || phase == Phase.STOPPING || phase == Phase.RUNNING) return;
        if (!snapshots.isEmpty() && !atLatest()) {
            if (!clock.start(AnimationClock.Mode.HISTORY)) return;
            status("只读回放  ·  程序不会前进");
            refresh();
            clock.schedule();
        } else if (phase == Phase.IDLE) {
            start(true, true);
        } else if (phase == Phase.PAUSED && atLatest() && debug != null) {
            if (autoSteps >= autoBudget) { showStepLimit(); return; }
            if (snapshots.getLast().cause() == DebugSnapshot.Cause.EXCEPTION) {
                status("异常已暂停，请检查调用栈后手动继续。");
                return;
            }
            if (!clock.start(AnimationClock.Mode.LIVE)) return;
            status("逐行动画  ·  第 " + snapshots.getLast().line() + " 行");
            refresh();
            clock.schedule();
        }
    }
    public void pauseAnimation() {
        if (!clock.active()) return;
        clock.stop();
        if (phase == Phase.RUNNING) status("正在完成当前一步，随后暂停");
        else status("动画已暂停  ·  第 " + snapshots.get(position).line() + " 行");
        refresh();
    }
    private void animationHidden() {
        if (closed) return;
        status("离开实验室，动画已暂停");
        refresh();
    }
    private void showStepLimit() {
        status("本次已自动执行 " + autoSteps + " 步，已暂停。可手动单步、继续或停止。");
    }
    private void advanceAnimation() {
        if (clock.mode() == AnimationClock.Mode.HISTORY) {
            if (atLatest()) { pauseAnimation(); return; }
            int next = position + 1;
            boolean stopHere = next == snapshots.size() - 1 || editor.breakpoints().contains(snapshots.get(next).line())
                    || snapshots.get(next).cause() == DebugSnapshot.Cause.EXCEPTION;
            if (stopHere) clock.stop();
            display(next, true);
            if (!stopHere) clock.schedule();
        } else if (clock.mode() == AnimationClock.Mode.LIVE) {
            if (phase != Phase.PAUSED || !atLatest() || debug == null) { pauseAnimation(); return; }
            if (autoSteps >= autoBudget) { pauseAnimation(); showStepLimit(); return; }
            dispatch(DebugSession.Command.INTO, true);
        }
    }

    private static Tab tab(String title, Node node) {
        Tab tab = new Tab(title, node);
        tab.setClosable(false);
        return tab;
    }
    private static Button action(String title, String help, Runnable action) {
        Button button = new Button(title);
        button.setTooltip(new Tooltip(help));
        button.setOnAction(event -> action.run());
        return button;
    }
    private static Separator separator() {
        var line = new Separator(Orientation.VERTICAL);
        line.setPrefHeight(16);
        return line;
    }

    private void showStops() {
        int n = editor.breakpoints().size();
        stops.setText(n == 0 ? "点击行号设置断点" : n + " 个断点");
        clear.setDisable(n == 0);
    }
    private void status(String message) {
        status.setText(message);
        status.setTooltip(new Tooltip(message));
    }
    private void edited() {
        if (!snapshots.isEmpty()) {
            resetHistory();
            status("源码已修改，重新调试可查看新现场。");
        }
    }
    private void resetHistory() {
        clock.stop();
        autoSteps = 0;
        snapshots.clear();
        position = -1;
        finalMessage = finalConsole = "";
        editor.highlight(0);
        inspector.reset();
        refresh();
    }
    private void refresh() {
        boolean idle = phase == Phase.IDLE;
        if (phase == Phase.RUNNING && !closed) outputUpdates.play();
        else outputUpdates.stop();
        boolean canStep = phase == Phase.PAUSED && atLatest();
        editor.setEditable(idle);
        input.setEditable(idle);
        runButton.setDisable(!idle);
        debugButton.setDisable(!idle);
        stopButton.setDisable(idle || phase == Phase.STOPPING);
        boolean replay = !snapshots.isEmpty() && !atLatest();
        boolean playing = clock.active();
        animate.setText(playing ? (clock.mode() == AnimationClock.Mode.HISTORY ? "暂停回放" : "暂停动画")
                : replay ? "播放历史" : "逐行动画");
        animate.setDisable(!playing && phase != Phase.IDLE && phase != Phase.PAUSED);
        animate.setTooltip(new Tooltip(playing ? "停止自动前进，保留当前现场" : replay ?
                "仅播放已有快照，遇到当前设置的断点或末帧停止" :
                "每次执行一行，自动进入用户函数。命中断点时暂停。"));
        for (var action : List.of(into, over, out, resume)) action.setDisable(!canStep);
        restore.setDisable(!idle || pastRuns.getSelectionModel().getSelectedItem() == null);
        boolean canView = idle || phase == Phase.PAUSED;
        older.setDisable(!canView || position <= 0);
        newer.setDisable(!canView || position < 0 || atLatest());
        nextBreakpoint.setDisable(!canView || position < 0 || atLatest());
        timeline.setDisable(!canView || snapshots.size() < 2);
        syncing = true;
        try {
            int first = snapshots.isEmpty() ? 0 : snapshots.getFirst().number();
            int last = snapshots.isEmpty() ? 0 : snapshots.getLast().number();
            int here = snapshots.isEmpty() ? 0 : snapshots.get(position).number();
            timeline.setMin(first);
            timeline.setMax(Math.max(first + 1, last));
            if (!timeline.isValueChanging()) timeline.setValue(here);
        } finally { syncing = false; }
        live.setDisable(!canView || position < 0 || atLatest());
        live.setText(idle ? "最后一帧" : "回到现场");
        cursor.setText(snapshots.isEmpty() ? "0 / 0" : snapshots.get(position).number() + " / " + snapshots.getLast().number());
        String engine = language.debugger();
        mode.setText(playing ? (clock.mode() == AnimationClock.Mode.HISTORY ? "只读回放" : engine + " 动画") : switch (phase) {
            case IDLE -> snapshots.isEmpty() ? language.display() : "历史快照";
            case RUNNING -> debug == null ? language == Language.JAVA ? "独立 JVM" : "独立进程" : engine;
            case STOPPING -> "终止中";
            case PAUSED -> atLatest() ? engine + " 现场" : "历史快照";
        });
    }
    private void start(boolean debugging) { start(debugging, false); }
    private void start(boolean debugging, boolean animation) {
        if (closed || phase != Phase.IDLE) return;
        resetHistory();
        if (animation && !clock.start(AnimationClock.Mode.LIVE)) return;
        long id = ++generation;
        String source = editor.getCode();
        String standardInput = stdin();
        phase = Phase.RUNNING;
        terminal.getSelectionModel().select(consoleTab);
        console.clear();
        status(switch (language) {
            case JAVA -> "正在准备独立 JVM";
            case CPP -> "正在准备 C++ 工具链";
            case PYTHON -> "正在准备本地 Python 解释器";
        });
        if (debugging) {
            Consumer<String> report = progress -> ui(id, () -> {
                if (!clock.active() || snapshots.isEmpty()) status(progress);
            });
            Consumer<DebugSnapshot> onPause = pause -> ui(id, () -> suspend(pause));
            ProgramDebug session = switch (language) {
                case JAVA -> new DebugSession(report, onPause);
                case CPP -> new CppSession(report, onPause);
                case PYTHON -> new PythonSession(report, onPause);
            };
            session.setBreakpoints(editor.breakpoints());
            debug = session;
            Thread.startVirtualThread(() -> {
                var result = session.run(source, standardInput, animation);
                ui(id, () -> finish(source, standardInput, true, result));
            });
        } else {
            Consumer<String> report = progress -> ui(id, () -> status(progress));
            ProgramRun job = ProgramRun.create(language, report);
            ordinary = job;
            Thread.startVirtualThread(() -> {
                try (job) {
                    var result = job.execute(source, standardInput);
                    ui(id, () -> finish(source, standardInput, false, result));
                }
            });
        }
        refresh();
    }

    private void ui(long id, Runnable task) {
        Platform.runLater(() -> { if (!closed && generation == id) task.run(); });
    }
    private void suspend(DebugSnapshot snapshot) {
        if (phase == Phase.STOPPING) return;
        phase = Phase.PAUSED;
        if (snapshots.size() >= MAX_STOPS) snapshots.removeFirst();
        snapshots.add(snapshot);
        boolean auto = clock.mode() == AnimationClock.Mode.LIVE;
        boolean interrupted = snapshot.cause() == DebugSnapshot.Cause.BREAKPOINT
                || snapshot.cause() == DebugSnapshot.Cause.EXCEPTION;
        boolean limit = auto && !interrupted && autoSteps >= autoBudget;
        if (auto && (interrupted || limit)) clock.stop();
        display(snapshots.size() - 1, true);
        if (limit) showStepLimit();
        if (clock.mode() == AnimationClock.Mode.LIVE) clock.schedule();
    }
    private void dispatch(DebugSession.Command action) { dispatch(action, false); }
    private void dispatch(DebugSession.Command action, boolean automatic) {
        if (!automatic) pauseAnimation();
        if (phase == Phase.IDLE && snapshots.isEmpty()) { debug(); return; }
        if (phase == Phase.IDLE) { status("这是已结束的调试记录。如需重新运行，请点击“调试”。"); return; }
        if (phase != Phase.PAUSED || debug == null) return;
        if (!atLatest()) { status("当前正在查看历史，点击“回到现场”后才能推进程序。"); return; }
        debug.setBreakpoints(editor.breakpoints());
        if (!debug.command(action)) { pauseAnimation(); return; }
        phase = Phase.RUNNING;
        if (automatic) autoSteps++;
        else {
            status("运行中，右侧保留上一次暂停的快照");
        }
        refresh();
    }
    private boolean atLatest() { return position >= 0 && position == snapshots.size() - 1; }
    private void display(int at, boolean animateBoard) {
        if ((phase != Phase.PAUSED && phase != Phase.IDLE) || at < 0 || at >= snapshots.size()) return;
        position = at;
        DebugSnapshot s = snapshots.get(at);
        inspector.show(s, at > 0 ? snapshots.get(at - 1) : null, animateBoard);
        String note = s.reason() + "  ·  第 " + s.line() + " 行" + (s.truncated() ? "  ·  部分数据已截取" : "");
        if (phase == Phase.IDLE && atLatest()) {
            status(finalMessage + "，保留最后一次暂停");
            console.show(finalConsole, false);
        } else {
            status((atLatest() ? "" : "只读回看  ·  ") + note);
            console.show(s.stdout() + (s.stderr().isBlank() ? "" : "\n标准错误\n" + s.stderr()), false);
        }
        refresh();
    }
    private void streamOutput() {
        if (phase != Phase.RUNNING || closed || getScene() == null) return;
        String content = ordinary != null ? ordinary.currentOutput() : debug != null ? debug.currentOutput() : "";
        if (content.isEmpty() || content.equals(console.getText())) return;
        console.show(content, true);
    }
    private static String renderResult(JvmRun.Outcome result) {
        String output = result.stdout();
        if (!result.stderr().isBlank()) output += (output.isBlank() ? "" : "\n") + "标准错误\n" + result.stderr();
        if (!result.ok()) output += (output.isBlank() ? "" : "\n") + result.message();
        return output;
    }
    private void finish(String source, String in, boolean debugging, JvmRun.Outcome result) {
        clock.stop();
        ordinary = null;
        debug = null;
        phase = Phase.IDLE;
        finalMessage = result.message().lines().findFirst().orElse("已结束");
        finalConsole = renderResult(result);
        console.show(finalConsole, false);
        if (result.line() > 0) editor.error(result.line(), result.column());
        if (!snapshots.isEmpty()) display(snapshots.size() - 1, false);
        else status(finalMessage + (result.ok() && finalConsole.isEmpty() ? "  ·  无输出" : ""));
        String stamp = LocalTime.now().format(DateTimeFormatter.ofPattern("HH:mm:ss"));
        var history = pastRuns.getItems();
        history.addFirst(new RunEntry(stamp, source, in, debugging, result));
        if (history.size() > MAX_HISTORY) history.removeLast();
        pastRuns.getSelectionModel().selectFirst();
        refresh();
    }

    private void restore() {
        RunEntry entry = pastRuns.getSelectionModel().getSelectedItem();
        if (phase != Phase.IDLE || entry == null) return;
        open(entry.source());
        setStdin(entry.input());
        status("已载入 " + entry.stamp() + " 的源码和输入。");
    }
    public void stop() {
        pauseAnimation();
        if (phase == Phase.IDLE || phase == Phase.STOPPING) return;
        phase = Phase.STOPPING;
        status("正在终止子进程");
        cancelChildren();
        refresh();
    }
    private void cancelChildren() {
        var session = debug;
        var job = ordinary;
        if (session != null) session.cancel();
        if (job != null) job.cancel();
    }
    private void abandon() {
        clock.stop();
        outputUpdates.stop();
        generation++;
        cancelChildren();
        ordinary = null;
        debug = null;
        phase = Phase.IDLE;
    }
    @Override public void close() { closed = true; abandon(); }
}
