package cn.algostudio.debugger;

import cn.algostudio.core.Language;
import javafx.event.EventType;
import javafx.scene.Scene;
import javafx.scene.input.KeyCode;
import javafx.scene.input.KeyEvent;
import javafx.scene.input.MouseButton;
import javafx.scene.input.MouseEvent;
import javafx.scene.layout.StackPane;
import javafx.stage.Stage;
import org.fxmisc.richtext.CodeArea;
import org.junit.jupiter.api.Test;

import java.util.*;
import java.util.stream.Collectors;
import java.util.stream.IntStream;

import static org.junit.jupiter.api.Assertions.*;

class JavaEditorTest {
    @Test void sqlWalkthroughUsesSqlTokensWithoutChangingExecutableLanguages() {
        String text="sElEcT COUNT(*) FROM scores WHERE score IS NOT NULL AND label = 'it''s (ok)' -- ( ignored\nORDER BY score;";
        var tokens=new JavaTokens(text,Language.JAVA,true);
        assertEquals(text.length(),tokens.spans.length());
        for(var sample:java.util.Map.of("sElEcT","j-keyword","COUNT","j-method","NULL","j-number",
                "'it''s (ok)'","j-string","-- ( ignored","j-comment","ORDER","j-keyword").entrySet()){
            int at=text.indexOf(sample.getKey());
            tokens.spans.subView(at,at+sample.getKey().length()).forEach(span->
                    assertEquals(List.of(sample.getValue()),span.getStyle(),sample.getKey()));
        }
        assertEquals(text.indexOf(')'),tokens.pair(text.indexOf('(')));
        assertEquals(-2,tokens.pair(text.lastIndexOf('(')));
        for(var language:Language.values()){
            var normal=new JavaTokens("select",language).spans;
            normal.forEach(span->assertFalse(span.getStyle().contains("j-keyword")));
        }
    }
    private static void styled(String text, String word, String expected) {
        int i = text.indexOf(word);
        assertTrue(i >= 0, word);
        var spans = new JavaTokens(text, Language.PYTHON).spans;
        assertEquals(text.length(), spans.length());
        var part = spans.subView(i, i + word.length());
        part.forEach(span -> assertEquals(expected.isEmpty() ? List.of() : List.of(expected), span.getStyle(), word));
    }

    @Test void pythonKeywordsNumbersAndOperators() {
        String program = """
                @cache
                def solve(items: list[int]) -> bool:
                    match items:
                        case [a, b]:
                            return a // 2 == b and True  # 整除
                    return None
                type Key = tuple[int, str]
                match = type(items)
                product = a @ b
                z = 0b110 + 0o64 + 0x1_f + .75e-2j + 1_000
                """;
        for (String keyword : List.of("def", "return", "and", "match", "case", "type")) styled(program, keyword, "j-keyword");
        for (String number : List.of("True", "None", "2", "0b110", "0o64", "0x1_f", ".75e-2j", "1_000"))
            styled(program, number, "j-number");
        styled(program, "solve", "j-method");
        styled(program, "list", "j-type");
        styled(program, "@cache", "j-annotation");
        styled(program, "//", "");
        styled(program, "@ b", "");
        styled(program, "# 整除", "j-comment");
        styled("match = value", "match", "");
        styled("type(items)", "type", "j-method");
    }

    @Test void quotedPythonContentAndCommentsDoNotBreakBracketMatching() {
        for (String literal : List.of("'''x\n] # )'''", "\"\"\"x\n# )\"\"\"", "rb']'", "R\"(]\"",
                "f'{row['name']} [{{) }}]'", "t\"{x['#']} {3 // 2}\"", "rf'{{text}} {f\"{x}\"}'",
                "f'{n:#08x}'", "f'{n:{width:#d}}'", "f'{x[1:2] # ]\n}'")) {
            String text = "check(" + literal + ", # ]\n    True)";
            styled(text, literal, "j-string");
            styled(text, "True", "j-number");
            JavaTokens tokens = new JavaTokens(text, Language.PYTHON);
            assertEquals(text.length() - 1, tokens.pair(5), literal);
            assertEquals(-2, tokens.pair(text.lastIndexOf(']')));
        }
        assertTrue(JavaTokens.pythonBlock("    if s == '#':  # 注释"));
        assertTrue(JavaTokens.pythonBlock("if f\"{data[\"#key\"]}\":"));
        assertFalse(JavaTokens.pythonBlock("s = 'unfinished:"));
        assertFalse(JavaTokens.pythonBlock("    print('a:')  # 注释:"));
        assertFalse(JavaTokens.pythonBlock("    value = a[lo:hi]"));
    }

    @Test void partialEditsAndLanguageSwitchesKeepEveryCharacter() {
        String text = "def search(a: list[int]):\n    s = f\"{a[0] if a else '无'}\"\n" +
                "    return a[(len(a) - 1) // 2] # ]\n" + "value = t'''[ ]\n{target}'''";
        for (var language : Language.values()) {
            for (int i = 0; i <= text.length(); i++)
                assertEquals(i, new JavaTokens(text.substring(0, i), language).spans.length());
        }
        String nested = "f'{".repeat(12000);
        assertEquals(nested.length(), new JavaTokens(nested, Language.PYTHON).spans.length());
        assertEquals(3, new JavaTokens("(//)\n", Language.PYTHON).pair(0));
        for (var lang : List.of(Language.JAVA, Language.CPP))
            assertEquals(5, new JavaTokens("(//)\n)", lang).pair(0));
    }

    @Test void executionBandKeepsTimeForReadingAtEveryPlaybackSpeed() {
        for (int distance : new int[]{1, 2, 5, 20, 2000}) {
            for (int base : new int[]{800, 1050}) {
                double previous = Double.POSITIVE_INFINITY;
                for (double rate : cn.algostudio.core.PlaybackRates.VALUES) {
                    double step = base / rate;
                    double duration = ExecutionSlide.durationMillis(distance, step);
                    assertTrue(duration >= 60 && duration <= 340);
                    assertTrue(duration <= step * .65 && duration <= previous);
                    previous = duration;
                }
            }
        }
    }

    // Scene checks share LabPaneTest's single JavaFX toolkit.
    static void checkSlide(Language language) {
        var editor = new JavaEditor();
        editor.setLanguage(language);
        editor.setEditable(false);
        editor.setCode(IntStream.rangeClosed(1, 34).mapToObj(n -> "    x = " + n).collect(Collectors.joining("\n")));
        var panel = new StackPane(editor);
        new Scene(panel, 430, 355);
        editor.highlight(4);
        panel.applyCss(); panel.layout();
        var area = (CodeArea)editor.lookup(".code-area");
        var band = (javafx.scene.layout.Region)area.lookup(".j-execution-slide");
        try {
            assertFalse(band.isVisible(), "no prior position on first open");
            assertTrue(band.isMouseTransparent());
            assertFalse(band.isManaged());
            var old = editor.highlightBounds().orElseThrow();
            editor.highlight(8);
            panel.applyCss(); panel.layout();
            assertTrue(band.isVisible());
            assertEquals(old.getMinY(), band.getLayoutY(), .51);
            assertEquals(8, editor.highlightedLine());
            assertTrue(area.getParagraph(7).getParagraphStyle().contains("j-active"));
            assertFalse(area.getParagraph(3).getParagraphStyle().contains("j-active"));
            var row = (javafx.scene.layout.Region)area.getParagraphGraphic(7).getParent();
            assertNull(row.getBackground(), "a second highlight must not appear under the destination");
            var y = band.getLayoutY();
            editor.highlight(6);
            panel.applyCss(); panel.layout();
            assertEquals(y, band.getLayoutY(), .51, "rapid input must retarget the current band");
            editor.setReduced(true);
            assertFalse(band.isVisible());
            editor.highlight(9);
            panel.applyCss(); panel.layout();
            assertFalse(band.isVisible());
            assertNotNull(((javafx.scene.layout.Region)area.getParagraphGraphic(8).getParent()).getBackground());
            editor.setReduced(false);
            editor.highlight(9);
            assertFalse(band.isVisible(), "successive events on one line stay still");
            editor.highlight(5);
            assertTrue(band.isVisible());
            editor.error(10, 3);
            assertFalse(band.isVisible());
            editor.highlight(7);
            panel.applyCss(); panel.layout();
            editor.highlight(5);
            editor.setCode("print(1)");
            assertFalse(band.isVisible());
            assertEquals(0,editor.highlightedLine());
        } finally { panel.getChildren().clear(); }
        assertFalse(band.isVisible());
    }

    // Exercise the real movement calculation on a controlled JavaFX pulse clock.
    static void checkSlideTrajectory() {
        var editor = new JavaEditor();
        var root = new StackPane(editor);
        new Scene(root,480,360);
        editor.setCode("one\ntwo\nthree\nfour\nfive\nsix\nseven\neight");
        root.applyCss(); root.layout();
        var area = (CodeArea)editor.lookup(".code-area");
        int[] parked = {0};
        var slide = new ExecutionSlide(area,new javafx.scene.layout.Region(),() -> parked[0]++);
        try {
            long time = 10_000_000_000L;
            slide.move(2, 6, 1050);
            slide.layout(); slide.handle(time);
            double start = slide.node().getLayoutY();
            slide.handle(time + 94_000_000L);
            double halfway = slide.node().getLayoutY();
            assertTrue(start < halfway && halfway < rowCenter(area, 4));
            assertTrue(halfway > rowCenter(area, 1));
            slide.move(6, 1, 1050);
            slide.layout();
            assertEquals(halfway, slide.node().getLayoutY(), .01);
            slide.handle(time + 100_000_000L);
            slide.handle(time + 200_000_000L);
            assertTrue(slide.node().getLayoutY() > 0 && slide.node().getLayoutY() < halfway);
            slide.handle(time + 500_000_000L);
            assertFalse(slide.moving());
            assertEquals(1,parked[0]);
            // A second layout of a newly installed listing can move its target
            // before the next pulse. The old viewport coordinate must survive.
            var inherited = new javafx.geometry.BoundingBox(0, 44, 280, 47);
            slide.inherit(inherited, 6, 1050);
            slide.layout();
            double oldY = rowCenter(area, 5);
            editor.setFontSize(20);
            root.applyCss(); root.layout(); root.layout();
            assertNotEquals(oldY, rowCenter(area, 5));
            slide.layout();
            assertEquals(44, slide.node().getLayoutY(), .01);
            assertEquals(47, slide.node().getHeight(), .01);
            slide.finish();

            // The source is still visible when the viewport pans near the edge.
            // At zero elapsed time the code may scroll, but the band must not
            // drift backwards with the departing row.
            editor.setCode("row\n".repeat(50));
            root.applyCss(); root.layout();
            area.showParagraphAtCenter(20);
            root.layout();
            slide.move(21, 23, 1050);
            slide.layout();
            double initial = slide.node().getLayoutY(), before = rowCenter(area, 20);
            area.scrollYBy(13);
            root.layout(); root.layout();
            assertTrue(rowCenter(area,20) < before - 10);
            slide.layout();
            assertEquals(initial, slide.node().getLayoutY(), .01);
            slide.finish();

            // After a page change the next statement can end up at exactly
            // the previous screen position. Exercise both directions.
            for (int target : new int[]{25, 17}) {
                area.showParagraphAtCenter(20);
                root.layout(); root.layout();
                slide.move(21, target, 1400);
                double origin = slide.node().getLayoutY();
                double center = rowCenter(area, 20);
                area.showParagraphAtCenter(target - 1);
                root.layout(); root.layout();
                assertEquals(center, rowCenter(area, target - 1), .51);
                assertTrue(slide.separateLanding());
                root.layout(); root.layout();
                slide.layout();
                assertEquals(origin, slide.node().getLayoutY(), .01);
                double distance = rowCenter(area, target - 1) - center;
                assertTrue(distance * Math.signum(target - 21) >= 8);
                slide.handle(time);
                slide.handle(time + 100_000_000L);
                double progress = (slide.node().getLayoutY() - origin) / distance;
                assertTrue(progress > .1 && progress < .9);
                slide.finish();
            }
        } finally { slide.finish(); root.getChildren().clear(); }
    }

    static void checkCopyAndIndent() {
        List<String> copied = new ArrayList<>();
        var editor = new JavaEditor(copied::add);
        editor.setEditable(false);
        editor.setLanguage(Language.PYTHON);
        assertFalse(editor.isCpp());
        String source = "x = 42\nprint(x)\n# 第三行\n" + "counter += 2\n".repeat(29);
        editor.setCode(source);
        editor.setBreakpoints(Set.of(1));
        var root = new StackPane(editor);
        // RichTextFX uses screenToLocal when dragging. Supply coordinates without showing a window.
        var stage = new Stage();
        stage.setX(100); stage.setY(100);
        stage.setScene(new Scene(root, 380, 212));
        try {
            editor.highlight(2);
            root.applyCss(); root.layout();
            var area = (CodeArea)editor.lookup(".code-area");
            assertTrue(area.getAccessibleText().contains("Python"));
            assertTrue(area.getStyleOfChar(source.indexOf("print")).contains("j-method"));
            var menu = area.getContextMenu().getItems();
            assertTrue(menu.getFirst().isDisable());
            double y1 = rowCenter(area, 0), y2 = rowCenter(area, 1);
            double x1 = area.getParagraphGraphic(0).getLayoutBounds().getWidth() + 5;
            drag(area, MouseEvent.MOUSE_PRESSED, x1, y1);
            editor.highlight(27);
            root.applyCss(); root.layout();
            assertEquals(27, editor.highlightedLine());
            assertTrue(area.allParToVisibleParIndex(0).isPresent());
            drag(area, MouseEvent.DRAG_DETECTED, x1 + 4, y1);
            drag(area, MouseEvent.MOUSE_DRAGGED, 190, y2);
            drag(area, MouseEvent.MOUSE_RELEASED, 190, y2);
            String selection = area.getSelectedText();
            assertTrue(selection.contains("42\nprint(x)"), selection);
            editor.highlight(21);
            root.applyCss(); root.layout();
            assertEquals(selection, area.getSelectedText());
            assertTrue(area.allParToVisibleParIndex(20).isPresent());
            assertFalse(menu.getFirst().isDisable());
            menu.getFirst().fire();
            menu.get(1).fire();
            assertEquals(selection, area.getSelectedText());
            area.fireEvent(new KeyEvent(KeyEvent.KEY_PRESSED, "", "", KeyCode.C, false,true,false,false));
            menu.getLast().fire();
            assertEquals(source, area.getSelectedText());
            assertEquals(List.of(selection, source, selection), copied);
            assertEquals(Set.of(1),editor.breakpoints());
            assertEquals(source, editor.getCode());

            editor.setEditable(true);
            editor.setCode("    if x:  # 条件");
            area.moveTo(area.getLength());
            area.fireEvent(new KeyEvent(KeyEvent.KEY_PRESSED, "", "", KeyCode.ENTER, false,false,false,false));
            assertEquals("    if x:  # 条件\n        ", area.getText());
        } finally {
            root.getChildren().clear();
            stage.setScene(null);
        }
    }

    private static double rowCenter(CodeArea area, int index) {
        var row = area.getParagraphGraphic(index).getParent();
        return area.sceneToLocal(row.localToScene(row.getLayoutBounds())).getCenterY();
    }
    private static void drag(CodeArea area, EventType<MouseEvent> type, double x, double y) {
        area.fireEvent(new MouseEvent(type, x, y, x, y, MouseButton.PRIMARY, 1, false, false, false, false,
                type != MouseEvent.MOUSE_RELEASED, false, false, false, false, false, null));
    }

    static void checkWrappedLayout(Language language) {
        String prefix = language == Language.PYTHON ? "    if item" : "    int item";
        String comment = language == Language.PYTHON ? "  # " : "  // ";
        String source = IntStream.rangeClosed(1, 64).mapToObj(i -> prefix + i
                + (language == Language.PYTHON ? " > 0:" : " = 0;")
                + (i % 3 == 0 ? comment + "处理跨行显示的注释".repeat(i % 4 + 1) : ""))
                .collect(Collectors.joining("\n"));
        var editor = new JavaEditor();
        editor.setLanguage(language);
        editor.setEditable(false);
        editor.setWrapText(true);
        editor.setCode(source);
        editor.highlight(41);
        var root = new StackPane(editor);
        new Scene(root, 320, 178);
        var area = (CodeArea)editor.lookup(".code-area");
        try {
            for (int i = 0; i < 56; i++) {
                int line = i == 0 ? 41 : 1 + (i / 7 * 29 + i % 7) % 64;
                if (i % 14 == 0) editor.setFontSize(12 + (i / 14) * 2);
                editor.highlight(line);
                if (i != 0) root.resize(i % 3 == 0 ? 235 : 348, i % 2 == 0 ? 96 : 205);
                // No deferred pulse, no retry. The actual paragraph must be in view after one pass.
                root.applyCss(); root.layout();
                String point = language + " step " + i + " L" + line;
                assertEquals(line, editor.currentLine(), point);
                assertEquals(line, editor.highlightedLine(), point);
                assertTrue(area.allParToVisibleParIndex(line - 1).isPresent(), point);
                var number = area.getParagraphGraphic(line - 1);
                assertTrue(number.getStyleClass().contains("j-gutter-active"), point);
                var row = number.getParent();
                var b = area.sceneToLocal(row.localToScene(row.getLayoutBounds()));
                assertTrue(b.getMinY() >= -.5 && b.getMaxY() <= Math.max(b.getHeight(), area.getHeight()) + .5,
                        point + " " + b + " in " + area.getHeight());
                assertEquals(1L, area.getParagraphs().stream().filter(p -> p.getParagraphStyle().contains("j-active")).count());
            }
        } finally {
            root.getChildren().clear();
        }
    }
}
