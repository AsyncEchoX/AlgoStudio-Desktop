package cn.algostudio.debugger;

import cn.algostudio.core.Language;
import cn.algostudio.core.PythonRuntime;
import javafx.application.Platform;
import javafx.scene.Scene;
import javafx.scene.control.*;
import cn.algostudio.renderer.VisualBoard;
import javafx.scene.image.PixelFormat;
import javafx.scene.image.WritableImage;
import javafx.scene.input.KeyCode;
import javafx.scene.input.KeyEvent;
import javafx.scene.input.MouseButton;
import javafx.scene.input.MouseEvent;
import javafx.scene.layout.StackPane;
import javafx.scene.layout.Region;
import javafx.scene.paint.Color;
import javafx.scene.text.Font;
import org.fxmisc.richtext.CodeArea;
import org.junit.jupiter.api.*;

import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Set;
import java.util.stream.Collectors;
import java.util.stream.IntStream;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicReference;

import static org.junit.jupiter.api.Assertions.*;

/** Real controls and rendering on a JavaFX scene without stealing desktop focus. */
@TestInstance(TestInstance.Lifecycle.PER_CLASS)
@Timeout(60)
class LabPaneTest {
    private final AtomicReference<Throwable> unexpected = new AtomicReference<>();
    private LabPane lab;
    private Scene scene;
    private StackPane root;
    private final String output = System.getenv("ALGOSTUDIO_DEBUG_SNAPSHOT_DIR");

    @BeforeAll void toolkit() throws Exception {
        CountDownLatch started = new CountDownLatch(1);
        Platform.startup(() -> {
            Platform.setImplicitExit(false);
            Thread.currentThread().setUncaughtExceptionHandler((thread, error) -> unexpected.compareAndSet(null, error));
            started.countDown();
        });
        assertTrue(started.await(10, TimeUnit.SECONDS));
    }
    @AfterAll void stop() { Platform.exit(); }

    @BeforeEach void setup() throws Exception {
        fx(() -> {
            Path font = Path.of("../algo-desktop/src/main/resources/fonts/JetBrainsMono-Regular.ttf");
            if (Files.isRegularFile(font)) Font.loadFont(font.toUri().toString(), 14);
            lab = new LabPane();
            root = new StackPane(lab);
            root.getStyleClass().add("studio");
            root.setStyle("-fx-font-family: 'Microsoft YaHei UI'; -fx-font-size: 13px;");
            scene = new Scene(root, 1140, 690);
            String sheet = System.getenv("ALGOSTUDIO_DEBUG_SHEET");
            Path css = sheet == null ? Path.of("../algo-desktop/src/main/resources/studio.css") : Path.of(sheet);
            if (Files.isRegularFile(css)) root.getStylesheets().add(css.toUri().toString());
            root.applyCss(); root.layout();
            return null;
        });
    }
    @AfterEach void release() throws Exception {
        fx(() -> { lab.close(); return null; });
        Throwable error = unexpected.getAndSet(null);
        if (error != null) fail(error);
    }

    @Test void debuggerAndHistoryHaveSelectableThreeQuarterSpeed() throws Exception {
        fx(() -> {
            var options = (ComboBox<?>) lab.lookup(".jdi-speed");
            assertEquals(java.util.List.of("0.25×","0.5×","0.75×","1×","1.5×","2×","4×","8×"),
                    options.getItems().stream().map(Object::toString).toList());
            var timer = new AnimationClock(root, () -> {}, () -> {});
            for (double rate : java.util.List.of(.5, .75, 1.0)) {
                lab.setAnimationSpeed(rate);
                assertEquals(cn.algostudio.core.PlaybackRates.label(rate),options.getValue().toString());
                timer.speed(rate);
                assertEquals(800.0 / rate,timer.interval(),.001);
            }
            return null;
        });
    }

    @Test void debugStepHistoryAndFinish() throws Exception {
        fx(() -> {
            lab.setFontSize(14);
            lab.editor().setBreakpoints(Set.of(8));
            lab.debug();
            return null;
        });
        await(() -> lab.isPaused() || !lab.isRunning());
        assertTrue(fx(lab::isPaused), fx(lab::output));
        assertEquals(8, fx(() -> lab.editor().highlightedLine()));
        fx(() -> { lab.stepOver(); return null; });
        await(() -> lab.historySize() == 2);
        assertEquals(9, fx(() -> lab.editor().highlightedLine()));
        shot("dark", 1180, 690, false);
        shot("small", 780, 470, false);
        shot("light", 1480, 875, true);
        fx(() -> {
            lab.showPrevious();
            assertTrue(lab.viewingHistory());
            assertEquals(8, lab.editor().highlightedLine());
            lab.resume();
            assertTrue(lab.isPaused());
            lab.showLatest();
            lab.editor().setBreakpoints(Set.of());
            assertFalse(lab.viewingHistory());
            lab.resume();
            return null;
        });
        await(() -> !lab.isRunning());
        assertEquals("1\n", fx(lab::output));
        assertTrue(fx(lab::viewingHistory));
        assertEquals(1, fx(lab::runCount));
        fx(() -> {
            CodeArea code = (CodeArea) lab.editor().lookup(".code-area");
            code.insertText(0, "// 修改代码后旧快照失效\n");
            return null;
        });
        assertFalse(fx(lab::viewingHistory));
        assertEquals(0, fx(lab::historySize));
    }

    @Test void realAnimationAndReadOnlyReplaySynchronizeFramesPointersAndOutput() throws Exception {
        String source = """
                public class Main {
                    static int twice(int n) {
                        int y=n*2;
                        return y;
                    }
                    public static void main(String[] args) {
                        int[] a={1,2,3};
                        int i=0, j=2;
                        System.out.print("A");
                        a[i]=twice(a[j]);
                        System.out.print("B");
                        i++;
                        System.out.print("C");
                    }
                }
                """;
        fx(() -> {
            lab.open(source);
            lab.editor().setBreakpoints(Set.of(11));
            lab.setAnimationSpeed(8);
            lab.playAnimation();
            assertTrue(lab.isAnimating());
            return null;
        });
        await(() -> !lab.isAnimating() && lab.isPaused());
        assertEquals(11, fx(() -> lab.editor().highlightedLine()));
        assertEquals(11, fx(() -> lab.editor().currentLine()));
        assertEquals("A", fx(lab::output));
        int last = fx(lab::historySize);
        assertTrue(last >= 7, "Includes STEP_INTO and return from helper");
        var handle = fx(() -> lab.childHandle().orElseThrow());
        fx(() -> {
            root.applyCss(); root.layout();
            MenuButton pointer = (MenuButton) lab.lookup(".jdi-indices");
            for (var item : pointer.getItems()) {
                if (item instanceof CustomMenuItem row && row.getContent() instanceof CheckBox box) box.fire();
            }
            String drawing = lab.lookup(".jdi-inspector").lookupAll("*").stream()
                    .filter(VisualBoard.class::isInstance).map(n -> n.getAccessibleText()).findFirst().orElseThrow();
            assertTrue(drawing.contains("i=0") && drawing.contains("j=2"), drawing);
            return null;
        });
        shot("indices", 1120, 620, false);
        fx(() -> {
            ((Slider) lab.lookup(".jdi-timeline")).setValue(1);
            assertTrue(lab.viewingHistory());
            assertEquals(7, lab.editor().currentLine());
            assertEquals("", lab.output());
            lab.editor().setBreakpoints(Set.of(10,3));
            ((Button)lab.lookup(".jdi-next-break")).fire();
            assertEquals(10, lab.editor().currentLine());
            assertEquals("A",lab.output());
            lab.nextBreakpoint();
            assertEquals(3, lab.editor().currentLine());
            assertTrue(((Label)lab.lookup(".jdi-scope")).getText().contains("main()  ›  twice()"));
            lab.seekHistory(1);
            lab.playAnimation();
            return null;
        });
        await(() -> !lab.isAnimating());
        assertEquals(10, fx(() -> lab.editor().currentLine()));
        assertEquals(last, fx(lab::historySize));
        assertTrue(handle.isAlive());
        assertTrue(fx(lab::viewingHistory));
        fx(() -> {
            lab.editor().setBreakpoints(Set.of(12,13));
            lab.nextBreakpoint();
            assertEquals(11,lab.editor().currentLine());
            assertFalse(lab.viewingHistory());
            lab.playAnimation();
            return null;
        });
        await(() -> !lab.isAnimating() && lab.isPaused());
        assertEquals(12, fx(() -> lab.editor().currentLine()));
        assertEquals("AB",fx(lab::output));
        fx(() -> { lab.playAnimation(); return null; });
        await(() -> !lab.isAnimating() && lab.isPaused());
        assertEquals(13,fx(() -> lab.editor().currentLine()));
        assertEquals("AB",fx(lab::output));
        fx(() -> {
            var drawing = lab.lookup(".jdi-inspector").lookupAll("*").stream()
                    .filter(VisualBoard.class::isInstance).findFirst().orElseThrow().getAccessibleText();
            assertTrue(drawing.contains("i=1") && drawing.contains("j=2"),drawing);
            lab.playAnimation();
            return null;
        });
        await(() -> !lab.isRunning());
        assertFalse(fx(lab::isAnimating));
        assertEquals("ABC",fx(lab::output));
        assertFalse(handle.isAlive());
    }

    @Test void manualPauseVisibilityLossAndStepBudgetStopOnlyAnimation() throws Exception {
        fx(() -> {
            lab.close();
            lab = new LabPane(6);
            root.getChildren().setAll(lab);
            lab.open(JudgeTest.main("int i=0;\nwhile(i<1000){\ni++;\n}\nSystem.out.println(i);"));
            lab.debug();
            return null;
        });
        await(lab::isPaused);
        var handle = fx(() -> lab.childHandle().orElseThrow());
        fx(() -> {
            lab.setAnimationSpeed(1);
            lab.playAnimation();
            assertTrue(lab.isAnimating());
            lab.pauseAnimation();
            assertFalse(lab.isAnimating());
            lab.playAnimation();
            root.setVisible(false);
            assertFalse(lab.isAnimating());
            root.setVisible(true);
            lab.playAnimation();
            root.getChildren().clear();
            assertFalse(lab.isAnimating());
            root.getChildren().add(lab);
            assertEquals(1,lab.historySize());
            assertTrue(lab.isPaused());
            lab.setAnimationSpeed(8);
            lab.playAnimation();
            return null;
        });
        await(() -> !lab.isAnimating() && lab.isPaused());
        assertEquals(7,fx(lab::historySize));
        assertTrue(handle.isAlive());
        fx(() -> {
            lab.playAnimation();
            assertFalse(lab.isAnimating());
            lab.stepOver();
            return null;
        });
        await(() -> lab.isPaused() && lab.historySize()==8);
        fx(() -> { lab.stop(); return null; });
        await(() -> !lab.isRunning());
        assertFalse(handle.isAlive());
    }

    @Test void exceptionInterruptsAutoSteppingUntilManualResume() throws Exception {
        fx(() -> {
            lab.open(JudgeTest.main("int n=0;\nSystem.out.println(7/n);"));
            lab.setAnimationSpeed(8);
            lab.playAnimation();
            return null;
        });
        await(() -> !lab.isAnimating() && lab.isPaused());
        fx(() -> {
            assertEquals(3,lab.editor().currentLine());
            lab.playAnimation();
            assertFalse(lab.isAnimating());
            lab.resume();
            return null;
        });
        await(() -> !lab.isRunning());
        assertTrue(fx(lab::output).contains("ArithmeticException"));
    }

    @Test void pythonAnimationReplaysRealLinesAndKeepsThreeDraftsSeparate() throws Exception {
        Assumptions.assumeTrue(PythonRuntime.available(), "需要随包 Python 3.14");
        fx(() -> {
            lab.setDraft(Language.JAVA, LabPane.EXAMPLE, "Java 输入", Set.of(8));
            lab.setDraft(Language.CPP, LabPane.CPP_EXAMPLE, "C++ 输入", Set.of(7));
            lab.setLanguage(Language.PYTHON);
            assertEquals(Language.PYTHON, lab.editor().language());
            assertEquals(LabPane.PYTHON_EXAMPLE, lab.editor().getCode());
            assertTrue(lab.stdin().startsWith("7 2"));
            clickGutter(5);
            lab.setAnimationSpeed(8);
            lab.playAnimation();
            return null;
        });
        await(() -> lab.isPaused() && !lab.isAnimating() || !lab.isRunning());
        assertTrue(fx(lab::isPaused), fx(lab::output));
        assertEquals(5, fx(() -> lab.editor().highlightedLine()));
        assertEquals(5, fx(() -> lab.editor().currentLine()));
        assertTrue(fx(lab::historySize) >= 7);
        shot("python", 1040, 610, false);
        fx(() -> {
            lab.stepOver();
            return null;
        });
        await(() -> lab.isPaused() || !lab.isRunning());
        fx(() -> {
            assertEquals(6, lab.editor().highlightedLine());
            int count = lab.historySize();
            lab.seekHistory(1);
            assertTrue(lab.viewingHistory());
            assertEquals(1, lab.editor().highlightedLine());
            lab.resume();
            assertTrue(lab.isPaused());
            lab.nextBreakpoint();
            assertEquals(5, lab.editor().highlightedLine());
            lab.showLatest();
            assertEquals(count, lab.historySize());
            assertEquals(6, lab.editor().highlightedLine());
            lab.editor().setBreakpoints(Set.of());
            lab.resume();
            return null;
        });
        await(() -> !lab.isRunning());
        assertEquals("1\n", fx(lab::output));
        fx(() -> {
            lab.setDraft(Language.PYTHON, "print(input())\n", "输入 🌞", Set.of(0, 1, 999));
            lab.setLanguage(Language.CPP);
            assertEquals(Set.of(7), lab.editor().breakpoints());
            assertEquals("C++ 输入", lab.stdin());
            assertEquals(LabPane.CPP_EXAMPLE, lab.editor().getCode());
            assertEquals(0, lab.runCount());
            lab.setCpp(false);
            assertEquals(Set.of(8), lab.editor().breakpoints());
            assertEquals("Java 输入", lab.stdin());
            assertEquals(0, lab.runCount());
            assertEquals("print(input())\n", lab.source(Language.PYTHON));
            assertEquals(Set.of(1), lab.breakpoint(Language.PYTHON));
            lab.setLanguage(Language.PYTHON);
            assertEquals("输入 🌞", lab.stdin());
            assertEquals(1, lab.runCount());
            assertEquals(0, lab.historySize());
            lab.run();
            return null;
        });
        await(() -> !lab.isRunning());
        assertEquals("输入 🌞\n", fx(lab::output));
        fx(() -> { lab.debug(); return null; });
        await(() -> lab.isPaused() || !lab.isRunning());
        assertTrue(fx(lab::isPaused), fx(lab::output));
        var child = fx(() -> lab.childHandle().orElseThrow());
        fx(() -> { lab.setLanguage(Language.JAVA); return null; });
        child.onExit().get(5, TimeUnit.SECONDS);
        assertFalse(fx(lab::isRunning));
        assertEquals("Java 输入", fx(() -> lab.stdin()));
    }

    @Test void cppAndJavaKeepIndependentDraftsAndCppPlaysRealFrames() throws Exception {
        Assumptions.assumeTrue(CppToolchain.available(), "需要随包 C++ 工具链");
        fx(() -> {
            assertEquals(0, lab.editor().highlightedLine());
            var changed = new AtomicReference<Set<Integer>>();
            lab.onBreakpointChange(changed::set);
            lab.setDraft(false, LabPane.EXAMPLE, "java 输入",Set.of(8));
            assertEquals(Set.of(8),changed.get());
            lab.setDraft(true, CppSessionTest.EXAMPLE, "C++ 输入",Set.of(0,10,9999));
            assertEquals(Set.of(8), lab.breakpoint(false));
            assertEquals(Set.of(10), lab.breakpoint(true));
            lab.setCpp(true);
            assertTrue(lab.isCpp());
            assertEquals(0, lab.editor().highlightedLine());
            assertEquals(Set.of(10), lab.editor().breakpoints());
            assertEquals(Set.of(10),changed.get());
            assertTrue(lab.editor().isCpp());
            assertEquals("C++ 输入",lab.stdin());
            assertEquals("java 输入",lab.stdin(false));
            assertEquals(LabPane.EXAMPLE,lab.source(false));
            var area = (CodeArea)lab.editor().lookup(".code-area");
            assertTrue(area.getStyleOfChar(0).contains("j-annotation"));
            assertTrue(area.getStyleOfChar(area.getAbsolutePosition(1,0)).contains("j-keyword"));
            lab.editor().setBreakpoints(Set.of(10));
            lab.setAnimationSpeed(8);
            lab.playAnimation();
            return null;
        });
        await(45,() -> lab.isPaused() && !lab.isAnimating() || !lab.isRunning());
        assertTrue(fx(lab::isPaused),fx(lab::output));
        assertEquals(10,fx(() -> lab.editor().currentLine()));
        int stops=fx(lab::historySize);
        assertTrue(stops>=6);
        shot("cpp",1040,610,false);
        fx(() -> {
            lab.seekHistory(1);
            assertEquals(7,lab.editor().highlightedLine());
            lab.editor().setBreakpoints(Set.of(3));
            lab.nextBreakpoint();
            assertEquals(3,lab.editor().currentLine());
            lab.showLatest();
            lab.resume();
            return null;
        });
        await(() -> !lab.isRunning());
        assertEquals("答案 10\n",fx(lab::output));
        assertEquals(1,fx(lab::runCount));
        fx(() -> {
            lab.setCpp(false);
            assertEquals(Set.of(8),lab.editor().breakpoints());
            assertEquals(0,lab.runCount());
            assertEquals(0,lab.historySize());
            assertEquals("java 输入",lab.stdin());
            lab.setCpp(true);
            assertEquals(Set.of(3),lab.editor().breakpoints());
            assertEquals(1,lab.runCount());
            assertEquals(CppSessionTest.EXAMPLE, lab.editor().getCode());
            lab.debug();
            return null;
        });
        await(45,() -> lab.isPaused() || !lab.isRunning());
        assertTrue(fx(lab::isPaused),fx(lab::output));
        var handle=fx(() -> lab.childHandle().orElseThrow());
        var programs=handle.descendants().toList();
        fx(() -> {lab.setCpp(false); return null;});
        handle.onExit().get(5,TimeUnit.SECONDS);
        for (var child:programs) assertFalse(child.isAlive());
        assertFalse(fx(lab::isRunning));
    }

    private void clickGutter(int line) {
        root.applyCss(); root.layout();
        var area = (CodeArea)lab.editor().lookup(".code-area");
        var label = area.getParagraphGraphic(line - 1);
        assertNotNull(label, "missing line number " + line);
        label.fireEvent(new MouseEvent(MouseEvent.MOUSE_PRESSED, 1, 1, 1, 1, MouseButton.PRIMARY, 1,
                false,false,false,false,true,false,false,false,false,true,null));
        root.applyCss(); root.layout();
        assertEquals(lab.editor().breakpoints().contains(line),
                area.getParagraphGraphic(line - 1).getStyleClass().contains("j-breakpoint"));
    }

    @Test void gutterKeyboardAndClearButtonPreserveIndependentJavaAndCppBreakpoints() throws Exception {
        fx(() -> {
            var saved = new AtomicReference<Set<Integer>>();
            lab.onBreakpointChange(saved::set);
            for (boolean cpp : new boolean[]{false, true}) {
                lab.setCpp(cpp);
                int line = cpp ? 7 : 8;
                clickGutter(line);
                assertEquals(Set.of(line), saved.get());
                clickGutter(line);
                assertEquals(Set.of(), saved.get());
                var area = (CodeArea)lab.editor().lookup(".code-area");
                area.moveTo(line - 1, 0);
                area.fireEvent(new KeyEvent(KeyEvent.KEY_PRESSED, "", "", KeyCode.F8, false,true,false,false));
                clickGutter(line + 1);
                assertEquals(Set.of(line, line + 1), lab.breakpoint(cpp));
                assertEquals(lab.breakpoint(cpp), saved.get());
                var clear = lab.lookupAll(".button").stream().filter(Button.class::isInstance).map(Button.class::cast)
                        .filter(b -> b.getText().equals("清空断点")).findFirst().orElseThrow();
                assertFalse(clear.isDisabled());
                clear.fire();
                assertTrue(clear.isDisabled());
                assertTrue(saved.get().isEmpty());
                clickGutter(line);
            }
            assertEquals(Set.of(8), lab.breakpoint(false));
            assertEquals(Set.of(7), lab.breakpoint(true));
            return null;
        });
    }

    @Test void editingBreakpointsDuringJdiPauseThenClosingReapsJvm() throws Exception {
        exercisePausedBreakpointsAndClose(false);
    }
    @Test void editingBreakpointsDuringGdbPauseThenClosingReapsDebuggerAndProgram() throws Exception {
        Assumptions.assumeTrue(CppToolchain.available(), "需要随包 C++ 工具链");
        exercisePausedBreakpointsAndClose(true);
    }

    private void exercisePausedBreakpointsAndClose(boolean cpp) throws Exception {
        int mid = cpp ? 7 : 8;
        fx(() -> {
            lab.setCpp(cpp);
            clickGutter(mid);
            lab.debug();
            return null;
        });
        await(45, () -> lab.isPaused() || !lab.isRunning());
        assertTrue(fx(lab::isPaused), fx(lab::output));
        var handle = fx(() -> lab.childHandle().orElseThrow());
        var programs = handle.descendants().toList();
        if (cpp) assertFalse(programs.isEmpty(), "GDB should own the paused program");
        fx(() -> {
            assertEquals(mid,lab.editor().highlightedLine());
            clickGutter(mid);
            clickGutter(mid + 1);
            assertEquals(mid,lab.editor().highlightedLine());
            assertEquals(Set.of(mid + 1),lab.breakpoint(cpp));
            lab.resume();
            return null;
        });
        await(() -> lab.isPaused() || !lab.isRunning());
        assertTrue(fx(lab::isPaused), fx(lab::output));
        fx(() -> {
            assertEquals(mid + 1,lab.editor().highlightedLine());
            lab.showPrevious();
            assertEquals(mid,lab.editor().highlightedLine());
            lab.nextBreakpoint();
            assertEquals(mid + 1,lab.editor().highlightedLine());
            assertFalse(lab.viewingHistory());
            lab.close();
            return null;
        });
        handle.onExit().get(5,TimeUnit.SECONDS);
        assertFalse(handle.isAlive());
        for (var child : programs) {
            child.onExit().get(5,TimeUnit.SECONDS);
            assertFalse(child.isAlive());
        }
    }

    @Test void racingPlayAndPauseNeverEnqueuesExtraCommands() throws Exception {
        fx(() -> {
            assertEquals(0,lab.editor().highlightedLine());
            lab.open(JudgeTest.main("int n=0;\nwhile(n<200) {\nn++;\n}\nSystem.out.println(n);"));
            lab.debug();
            return null;
        });
        await(lab::isPaused);
        fx(() -> {
            for (int i=0; i<60; i++) {
                lab.setAnimationSpeed(i%2==0?8:.25);
                lab.playAnimation();
                lab.pauseAnimation();
            }
            assertEquals(1,lab.historySize());
            lab.setAnimationSpeed(8);
            lab.playAnimation();
            return null;
        });
        await(()->lab.historySize()>=5);
        fx(()->{lab.pauseAnimation();return null;});
        await(lab::isPaused);
        int n=fx(lab::historySize);
        Thread.sleep(350);
        assertEquals(n,fx(lab::historySize));
        fx(()->{lab.playAnimation();lab.resume();return null;});
        await(()->!lab.isRunning());
        assertFalse(fx(lab::isAnimating));
        assertEquals("200\n",fx(lab::output));
    }

    @Test void adjacentWrappedAndDistantHighlightsKeepCaretAndTokenStyles() throws Exception {
        String sample = IntStream.rangeClosed(1,100).mapToObj(i -> "    int item" + i + " = " + i
                + ";" + (i == 28 ? " // " + "对比相邻元素，较大的留在右侧。".repeat(5) : "")).collect(Collectors.joining("\n"));
        fx(() -> {
            lab.open(sample);
            lab.editor().setEditable(false);
            lab.editor().setWrapText(true);
            root.setMinSize(780,470); root.setMaxSize(780,470); root.resize(780,470);
            root.applyCss(); root.layout();
            return null;
        });
        int first = assertHighlight(3);
        assertEquals(first, assertHighlight(4));
        assertEquals(first, assertHighlight(5));
        assertEquals(first, assertHighlight(5));
        int edge = fx(() -> {
            var area = (CodeArea)lab.editor().lookup(".code-area");
            return area.visibleParToAllParIndex(area.getVisibleParagraphs().size()-1)+1;
        });
        int shifted = assertHighlight(edge);
        assertTrue(shifted-first<=1,"Adjacent edge must not recenter the viewport: " + first + " -> " + shifted);
        assertTrue(assertHighlight(edge+1)-shifted<=2);
        assertTrue(assertHighlight(85)>60);
        assertHighlight(28);
        assertTrue(fx(() -> ((CodeArea)lab.editor().lookup(".code-area")).getParagraphLinesCount(27))>1);
        shot("wrapped",780,470,false);
        assertHighlight(29);
        assertHighlight(100);
        assertHighlight(1);
        fx(() -> {
            var area=(CodeArea)lab.editor().lookup(".code-area");
            area.moveTo(2,3);
            assertEquals(3,lab.editor().currentLine());
            assertEquals(1,lab.editor().highlightedLine());
            return null;
        });
        assertHighlight(1);
    }

    @Test void followingLongSourceKeepsContextAndShortLoopsSteadyAtNormalAndEightTimesSpeed() throws Exception {
        String sample = IntStream.rangeClosed(1,145).mapToObj(i -> "    int item" + i + " = " + i
                + ";" + (i % 19 == 0 ? " // " + "真实案例中的较长注释。".repeat(3) : "")).collect(Collectors.joining("\n"));
        fx(() -> {
            lab.open(sample);
            lab.editor().setEditable(false);
            lab.editor().setWrapText(true);
            root.applyCss(); root.layout();
            return null;
        });
        assertHighlight(64);
        Thread.sleep(180);
        double center = frameY(64);
        assertTrue(center > 60, "cross-screen jump too close to the top");
        int edge = fx(() -> {
            var area = (CodeArea)lab.editor().lookup(".code-area");
            return area.visibleParToAllParIndex(area.getVisibleParagraphs().size()-1)+1;
        });
        for (int delay : new int[]{800, 100}) {
            int target = edge;
            fx(() -> { lab.setAnimationSpeed(delay == 800 ? 1 : 8); return null; });
            assertHighlight(target);
            Thread.sleep(delay + 100L);
            double y = frameY(target);
            int loops = delay == 800 ? 1 : 4;
            for (int turn = 0; turn < loops; turn++) {
                assertHighlight(target - 1);
                Thread.sleep(delay);
                assertHighlight(target);
                Thread.sleep(delay);
                assertEquals(y, frameY(target), 1.5, "a loop should not shift the viewport each time");
            }
            edge = fx(() -> {
                var area = (CodeArea)lab.editor().lookup(".code-area");
                return area.visibleParToAllParIndex(area.getVisibleParagraphs().size()-1)+1;
            });
        }
        fx(() -> { lab.setReduced(true); return null; });
        assertHighlight(21);
        Thread.sleep(100);
        frameY(21);
    }

    private double frameY(int line) throws Exception {
        return fx(() -> {
            root.applyCss(); root.layout();
            var area = (CodeArea)lab.editor().lookup(".code-area");
            var row = (Region)area.getParagraphGraphic(line - 1).getParent();
            var bounds = area.sceneToLocal(row.localToScene(row.getLayoutBounds()));
            assertEquals(1L, executingRows(area));
            assertEquals(line, lab.editor().highlightedLine());
            assertEquals(line, lab.editor().currentLine());
            assertTrue(bounds.getMinY() >= 43, "insufficient context above line " + line + " at " + bounds.getMinY());
            assertTrue(area.getHeight() - bounds.getMaxY() >= 43,
                    "insufficient context below line " + line + " gap " + (area.getHeight() - bounds.getMaxY()));
            return bounds.getMinY();
        });
    }

    @Test void themedLineFrameStaysWithActiveParagraphWhileScrubbingAndScrolling() throws Exception {
        String sample = IntStream.rangeClosed(1,96).mapToObj(i -> "    int v" + i +
                " = " + i + "; // 记录当前路径的值").collect(Collectors.joining("\n"));
        fx(() -> {
            lab.open(sample);
            lab.editor().setEditable(false);
            lab.editor().setBreakpoints(Set.of(9));
            root.applyCss(); root.layout();
            return null;
        });
        assertHighlight(9);
        testFrameColor("#10baed", "#1b3347");
        shot("accent",1120,620,false);
        shot("white",1120,620,true);
        testFrameColor("#168dc3", "#e2f2ff");
        fx(() -> { root.getStyleClass().add("beige"); return null; });
        shot("beige",1120,620,true);
        testFrameColor("#198595", "#dfeeed");
        for (boolean reduced : new boolean[]{false, true}) {
            fx(() -> {
                lab.setReduced(reduced);
                var area = (CodeArea)lab.editor().lookup(".code-area");
                for(int i=0;i<80;i++) {
                    int line = 1 + (i*29)%95;
                    lab.editor().highlight(line);
                    lab.editor().highlight(line);
                    assertEquals(line,lab.editor().currentLine());
                    root.applyCss(); root.layout();
                    assertEquals(1L,executingRows(area),"at " + line);
                    assertTrue(area.getParagraphGraphic(line-1).getParent()
                            .getPseudoClassStates().contains(javafx.css.PseudoClass.getPseudoClass("executing")));
                }
                lab.editor().highlight(50);
                root.applyCss(); root.layout();
                area.showParagraphAtTop(0);
                root.applyCss(); root.layout();
                assertEquals(0L,executingRows(area));
                return null;
            });
            assertHighlight(50);
            testFrameColor("#198595", "#dfeeed");
        }
    }

    @Test void activeFrameHasTwoVisibleEdgesEvenOnWideAndHorizontallyScrolledSource() throws Exception {
        fx(() -> {
            lab.open("int x = 0;\n" + "x += 1; ".repeat(64) + "\nreturn x;");
            var editor = lab.editor();
            editor.setWrapText(false);
            root.applyCss(); root.layout();
            var area = (CodeArea)editor.lookup(".code-area");
            var band = (Region)area.lookup(".j-execution-slide");
            for (boolean reduced : new boolean[]{false, true}) {
                editor.setReduced(reduced);
                editor.highlight(0);
                for (int line : new int[]{1, 2, 3}) {
                    editor.highlight(line);
                    root.applyCss(); root.layout();
                    for (int x : new int[]{0, 180, 360, 0}) {
                        area.scrollXToPixel(x);
                        root.applyCss(); root.layout();
                        root.applyCss(); root.layout();
                        var row = (Region)area.getParagraphGraphic(line - 1).getParent();
                        var rect = area.sceneToLocal(row.localToScene(row.getLayoutBounds()));
                        assertEquals(1L, executingRows(area));
                        assertEquals(-x, rect.getMinX(), .6);
                        // While the editor is sliding, only the moving frame owns the
                        // background. Once settled it belongs to the actual paragraph.
                        assertEquals(!reduced && line > 1, band.isVisible());
                        var frame = band.isVisible() ? band : row;
                        if (band.isVisible()) assertNull(row.getBackground());
                        var bounds = area.sceneToLocal(frame.localToScene(frame.getLayoutBounds()));
                        var border = frame.getBackground().getFills().getFirst().getInsets();
                        assertEquals(6, bounds.getMinX() + border.getLeft(), .6);
                        assertEquals(area.getWidth() - 6, bounds.getMaxX() - border.getRight(), .6);
                        var glyphs = row.lookup(".paragraph-text");
                        assertNotNull(glyphs.getClip(), "long statements must not scroll under the line number");
                        var clip = area.sceneToLocal(glyphs.localToScene(glyphs.getClip().getBoundsInLocal()));
                        var gutter = (Region)area.getParagraphGraphic(line - 1);
                        assertTrue(clip.getMinX() >= gutter.getWidth() - .6);
                        assertTrue(clip.getMaxX() <= area.getWidth() - 7);
                    }
                }
            }
            editor.highlight(0);
            root.applyCss(); root.layout();
            assertEquals(0L, executingRows(area));
            assertNull(area.getParagraphGraphic(2).getParent().lookup(".paragraph-text").getClip());
            return null;
        });
    }

    private static long executingRows(CodeArea area) {
        return area.lookupAll(".paragraph-box").stream()
                .filter(row -> row.getPseudoClassStates().contains(javafx.css.PseudoClass.getPseudoClass("executing")))
                .count();
    }

    private void testFrameColor(String border, String fill) throws Exception {
        fx(() -> {
            root.applyCss(); root.layout();
            var area = (CodeArea)lab.editor().lookup(".code-area");
            var row = (Region)area.getParagraphGraphic(lab.editor().highlightedLine()-1).getParent();
            var band = (Region)area.lookup(".j-execution-slide");
            if (band.isVisible()) assertNull(row.getBackground());
            var frame = band.isVisible() ? band : row;
            assertNotNull(frame.getBackground());
            var layers = frame.getBackground().getFills();
            assertEquals(2,layers.size());
            assertEquals(Color.web(border),layers.get(0).getFill());
            assertEquals(Color.web(fill),layers.get(1).getFill());
            assertEquals(6,layers.get(0).getInsets().getLeft());
            assertEquals(1,layers.get(1).getInsets().getTop());
            return null;
        });
    }

    private int assertHighlight(int line) throws Exception {
        fx(() -> {
            lab.editor().highlight(line);
            root.applyCss(); root.layout();
            return null;
        });
        return fx(() -> {
            root.applyCss(); root.layout();
            JavaEditor editor = lab.editor();
            var area = (CodeArea)editor.lookup(".code-area");
            assertEquals(line,editor.currentLine());
            assertEquals(line,editor.highlightedLine());
            assertTrue(area.allParToVisibleParIndex(line-1).isPresent(),"Missing visible line " + line);
            assertTrue(area.getParagraph(line-1).getParagraphStyle().contains("j-active"));
            assertTrue(area.getParagraphGraphic(line-1).getStyleClass().contains("j-gutter-active"), "Gutter " + line);
            assertTrue(area.getStyleOfChar(area.getAbsolutePosition(line-1,4)).contains("j-keyword"),"Keyword " + line);
            assertEquals(1L,area.getParagraphs().stream().filter(p->p.getParagraphStyle().contains("j-active")).count());
            return area.visibleParToAllParIndex(0);
        });
    }

    @Test void suspendedChildSurvivesViewSwitchButNotReplacingCode() throws Exception {
        String example = JudgeTest.main("int[] a={1,2,3};\nint v=a[0];\nSystem.out.println(v);");
        fx(() -> {
            lab.open(example);
            lab.setStdin("初始输入");
            lab.editor().setBreakpoints(Set.of(3));
            lab.debug();
            return null;
        });
        await(lab::isPaused);
        var handle = fx(() -> lab.childHandle().orElseThrow());
        fx(() -> {
            assertFalse(lab.editor().isEditable());
            lab.editor().setCode("ignored while suspended");
            lab.setStdin("ignored");
            assertEquals(example, lab.editor().getCode());
            assertEquals("初始输入",lab.stdin());
            CodeArea editor = (CodeArea) lab.editor().lookup(".code-area");
            editor.fireEvent(new KeyEvent(KeyEvent.KEY_TYPED, "x", "", KeyCode.UNDEFINED, false,false,false,false));
            editor.fireEvent(new KeyEvent(KeyEvent.KEY_PRESSED, "", "", KeyCode.ENTER, false,false,false,false));
            assertEquals(example,lab.editor().getCode());
            root.getChildren().clear();
            return null;
        });
        assertTrue(handle.isAlive());
        fx(() -> {
            root.getChildren().add(lab);
            assertTrue(lab.isPaused());
            assertEquals(3,lab.editor().highlightedLine());
            lab.open(JudgeTest.main("System.out.print(\"新程序\");"));
            lab.run();
            return null;
        });
        handle.onExit().get(4,TimeUnit.SECONDS);
        assertFalse(handle.isAlive());
        await(() -> !lab.isRunning());
        assertEquals("新程序",fx(lab::output));
        assertEquals(1,fx(lab::runCount));
    }

    @Test void closingDuringPauseAndCompilationEndsOnlyOwnedProcess() throws Exception {
        fx(() -> { lab.debug(); return null; });
        await(lab::isPaused);
        var suspended = fx(() -> lab.childHandle().orElseThrow());
        fx(() -> { lab.close(); return null; });
        suspended.onExit().get(4,TimeUnit.SECONDS);
        assertFalse(suspended.isAlive());
        fx(() -> {
            lab = new LabPane();
            root.getChildren().setAll(lab);
            lab.run();
            return null;
        });
        await(() -> lab.childHandle().filter(ProcessHandle::isAlive).isPresent());
        var compiling = fx(() -> {
            var child = lab.childHandle().orElseThrow();
            lab.close();
            return child;
        });
        compiling.onExit().get(4,TimeUnit.SECONDS);
        assertFalse(compiling.isAlive());
    }

    @Test void liveOutputAndExplicitStopDuringUnboundedRun() throws Exception {
        fx(() -> {
            lab.open(JudgeTest.main("System.out.println(\"已启动\"); while (true) Thread.sleep(50);"));
            lab.run();
            return null;
        });
        await(() -> lab.output().contains("已启动"));
        var child = fx(() -> {
            assertTrue(lab.isRunning());
            var p = lab.childHandle().orElseThrow();
            lab.stop();
            return p;
        });
        child.onExit().get(4,TimeUnit.SECONDS);
        await(() -> !lab.isRunning());
        assertFalse(child.isAlive());
        assertTrue(fx(lab::output).contains("终止"));
    }

    @Test void outputQuotaDoesNotBlockUiAndInputChangesAreNotified() throws Exception {
        var saved = new AtomicReference<String>();
        fx(() -> {
            lab.open(JudgeTest.main("while(true) System.out.print(\"测\".repeat(16000));"));
            lab.onInputChange(saved::set);
            lab.setStdin("新的输入");
            lab.run();
            return null;
        });
        await(() -> !lab.isRunning());
        assertEquals("新的输入",saved.get());
        String text = fx(lab::output);
        assertTrue(text.contains("64 KiB"));
        assertFalse(text.contains("�"));
        assertTrue(text.length()<24000);
        fx(() -> { root.applyCss(); root.layout(); return null; });
        assertTrue(fx(() -> lab.editor().isEditable()));
    }

    @Test void newlineFloodKeepsBothEndsAccessibleInPages() throws Exception {
        fx(() -> {
            lab.open(JudgeTest.main("System.out.print(\"开始\" + \"\\n\".repeat(62000) + \"结束\");"));
            lab.run();
            return null;
        });
        await(() -> !lab.isRunning());
        assertEquals("开始" + "\n".repeat(62000) + "结束",fx(lab::output));
        fx(() -> {
            root.applyCss(); root.layout();
            OutputPane pane = (OutputPane) lab.lookup(".jdi-console");
            TextArea visible = (TextArea) pane.lookup(".text-area");
            var pages = (ComboBox<?>)pane.lookup(".combo-box");
            assertTrue(visible.getText().startsWith("开始"));
            assertTrue(visible.getLength() < 500);
            pages.getSelectionModel().selectLast();
            root.layout();
            assertTrue(visible.getText().endsWith("结束"));
            return null;
        });
    }

    @Test void compileErrorThenRecoverAndRun() throws Exception {
        fx(() -> {
            lab.open(JudgeTest.main("int k = ;"));
            lab.run();
            return null;
        });
        await(() -> !lab.isRunning());
        assertTrue(fx(lab::output).contains("编译失败"));
        assertEquals(2, fx(() -> lab.editor().currentLine()));
        shot("diagnostic", 980, 560, false);
        fx(() -> {
            lab.open(JudgeTest.main("System.out.println(new java.util.Scanner(System.in).nextInt() + 3);"));
            lab.setStdin("12");
            lab.run();
            return null;
        });
        await(() -> !lab.isRunning());
        assertEquals("15\n", fx(lab::output));
        assertEquals(2, fx(lab::runCount));
        assertEquals(0, fx(lab::historySize));
    }

    @Test void autoIndentLineNumbersAndBrackets() throws Exception {
        fx(() -> {
            JavaEditor editor = lab.editor();
            editor.setCode("class C {}\n// comment");
            editor.setBreakpoints(Set.of(2));
            root.applyCss(); root.layout();
            var area = (CodeArea) editor.lookup(".code-area");
            assertNotNull(area);
            assertFalse(area.getStyleOfChar(0).isEmpty());
            area.moveTo(9);
            area.fireEvent(new KeyEvent(KeyEvent.KEY_PRESSED, "", "", KeyCode.ENTER, false,false,false,false));
            assertEquals("class C {\n    \n}\n// comment", area.getText());
            assertEquals(Set.of(4), editor.breakpoints());
            editor.highlight(4);
            editor.find();
            return null;
        });
        shot("editor", 990, 570, false);
        JavaTokens tokens = new JavaTokens("(\")\" /*)*/ )");
        assertEquals(11, tokens.pair(0));
        assertEquals(-2, tokens.pair(2));
    }

    @Test void dragCopyWhileSteppingAndPythonIndent() throws Exception {
        fx(() -> { JavaEditorTest.checkCopyAndIndent(); return null; });
    }

    @Test void executionFrameSlidesInAllLanguagesAndRespectsReducedMotion() throws Exception {
        for (Language language : Language.values()) {
            fx(() -> { JavaEditorTest.checkSlide(language); return null; });
        }
    }

    @Test void executionFrameReversesFromCurrentPosition() throws Exception {
        fx(() -> { JavaEditorTest.checkSlideTrajectory(); return null; });
    }

    @Test void wrappedLineFollowsOnFirstLayoutAsViewportChanges() throws Exception {
        for (var language : cn.algostudio.core.Language.values()) {
            fx(() -> { JavaEditorTest.checkWrappedLayout(language); return null; });
        }
    }

    private <T> T fx(Callable<T> work) throws Exception {
        FutureTask<T> task = new FutureTask<>(work);
        Platform.runLater(task);
        return task.get(9, TimeUnit.SECONDS);
    }
    private void await(Callable<Boolean> predicate) throws Exception {
        await(14,predicate);
    }
    private void await(int seconds, Callable<Boolean> predicate) throws Exception {
        long end = System.nanoTime() + TimeUnit.SECONDS.toNanos(seconds);
        while (System.nanoTime() < end) {
            if (fx(predicate)) return;
            if (unexpected.get() != null) fail(unexpected.get());
            Thread.sleep(30);
        }
        fail("Timed out waiting for real scene state: " + fx(lab::output));
    }
    private void shot(String name, int width, int height, boolean light) throws Exception {
        fx(() -> {
            lab.setLight(light);
            root.getStyleClass().remove("light");
            if (light) root.getStyleClass().add("light");
            root.setMinSize(width, height);
            root.setPrefSize(width, height);
            root.setMaxSize(width, height);
            root.resize(width, height);
            root.applyCss(); root.layout();
            return null;
        });
        BufferedImage capture = fx(() -> {
            root.applyCss(); root.layout();
            assertTrue(lab.editor().getWidth() >= 240, "editor should remain usable");
            assertTrue(lab.editor().getHeight() >= 150, "editor should remain usable");
            assertFalse(lab.lookupAll(".j-gutter").isEmpty());
            WritableImage image = root.snapshot(null, null);
            int w = (int) image.getWidth(), h = (int) image.getHeight();
            assertTrue(w >= width);
            int[] pixels = new int[w * h];
            image.getPixelReader().getPixels(0, 0, w, h, PixelFormat.getIntArgbInstance(), pixels, 0, w);
            var buffer = new BufferedImage(w, h, BufferedImage.TYPE_INT_ARGB);
            buffer.setRGB(0, 0, w, h, pixels, 0, w);
            return buffer;
        });
        if (output != null && !output.isBlank()) {
            Files.createDirectories(Path.of(output));
            ImageIO.write(capture, "png", Path.of(output, "debugger-" + name + ".png").toFile());
        }
    }
}
