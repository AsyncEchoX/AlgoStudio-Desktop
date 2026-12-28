package cn.algostudio.renderer;

import cn.algostudio.core.Board;
import cn.algostudio.core.Board.*;
import javafx.application.Platform;
import javafx.animation.AnimationTimer;
import javafx.event.EventType;
import javafx.geometry.Point2D;
import javafx.scene.input.*;
import java.util.function.Predicate;
import javafx.scene.Scene;
import javafx.scene.canvas.Canvas;
import javafx.scene.image.PixelFormat;
import javafx.scene.layout.StackPane;
import org.junit.jupiter.api.*;

import java.util.*;
import java.util.concurrent.*;

import static cn.algostudio.core.Board.Kind.ARRAY;
import static cn.algostudio.core.Board.Mark.*;
import static org.junit.jupiter.api.Assertions.*;

/** Real off-screen FX scenes exercise rendering on Windows without taking focus from the user's desktop. */
final class VisualBoardTest {
    @BeforeAll static void toolkit() throws Exception {
        var ready = new CompletableFuture<Void>();
        Platform.startup(() -> ready.complete(null));
        ready.get(25, TimeUnit.SECONDS);
    }

    @AfterAll static void closeToolkit() { Platform.exit(); }

    private static void onFx(Runnable task) throws Exception {
        FutureTask<Void> future = new FutureTask<>(task, null);
        Platform.runLater(future);
        future.get(35, TimeUnit.SECONDS);
    }

    private static VisualBoard view(int width, int height) {
        var node = new VisualBoard();
        var root = new StackPane(node);
        new Scene(root, width, height);
        root.applyCss(); root.layout();
        return node;
    }

    private static int[] pixels(javafx.scene.Node node) {
        var image = node.snapshot(null, null);
        int w = (int)image.getWidth(), h = (int)image.getHeight();
        int[] buf = new int[w*h];
        image.getPixelReader().getPixels(0, 0, w, h, PixelFormat.getIntArgbInstance(), buf, 0, w);
        return buf;
    }

    private static Board binary() {
        return new Board(List.of(new Lane("nums", ARRAY, List.of("1","2","2","2","4","6","8"),
                Map.of("left",0,"mid",3,"right",7),0,7,List.of(3),List.of(),List.of(),-1,-1)),List.of(),List.of());
    }

    @Test void historyRestoresSamePixelsAndThemeIsReversible() throws Exception {
        onFx(() -> {
            var view = view(560,360); view.setReduced(true);
            Board original = binary();
            view.show(original, false);
            int[] dark = pixels(view);
            assertTrue(Arrays.stream(dark).distinct().limit(80).count() >= 80);
            view.show(Board.EMPTY, true); assertFalse(Arrays.equals(dark, pixels(view)));
            view.show(original, true); assertArrayEquals(dark, pixels(view));
            view.setLight(true); assertFalse(Arrays.equals(dark, pixels(view)));
            view.setLight(false); assertArrayEquals(dark, pixels(view));
            view.setBars(true); assertFalse(Arrays.equals(dark, pixels(view)));
            view.setBars(false); view.zoom(1.45); assertEquals(1.45, view.getZoom(), 1e-5);
            view.focusActive(); assertFalse(Arrays.equals(dark, pixels(view)));
            view.resetView(); assertArrayEquals(dark, pixels(view));
            view.zoom(Double.NaN); assertEquals(1., view.getZoom());
            assertEquals(1, view.getChildrenUnmodifiable().size());
            assertThrows(IllegalArgumentException.class, () -> view.setGraphView(3));
        });
    }

    @Test void binaryGhostIsAddressableWithoutDereferencingIndexN() throws Exception {
        onFx(() -> {
            var plan = new Block.Plan(binary(), 560, 360, new Block.Settings());
            var row = plan.blocks.getFirst();
            boolean ghostFound = false;
            for (int x=0; x<row.width; x+=5) for(int y=0; y<row.height; y+=5) {
                var hit = row.hit(x,y);
                if (hit != null && hit.info().contains("不可读取")) {
                    assertTrue(hit.info().contains("7")); ghostFound = true;
                }
            }
            assertTrue(ghostFound);
        });
    }

    @Test void swappingActuallyMovesAtTheHalfwayFrame() throws Exception {
        onFx(() -> {
            var cfg = new Block.Settings();
            var before = new Block.Plan(new Board(List.of(new Lane("A",ARRAY,List.of("2","1"))),
                    List.of(),List.of()),560,360,cfg);
            var after = new Block.Plan(new Board(List.of(new Lane("A",ARRAY,List.of("1","2"),Map.of(),
                    -1,-1,List.of(0,1),List.of(),List.of(),0,1)),List.of(),List.of()),560,360,cfg);
            var canvas = new Canvas(560,360);
            var ink = new Ink(canvas.getGraphicsContext2D(),false);
            var signatures = new HashSet<Integer>();
            for (double p : new double[]{0,.5,1}) {
                ink.gc.clearRect(0,0,560,360);
                after.paint(ink,before,p,0,0,560,360,true);
                signatures.add(Arrays.hashCode(pixels(canvas)));
            }
            assertEquals(3, signatures.size());
        });
    }

    @Test void treeFoldingAndCyclesAreFinite() {
        var vertices = List.of(new Vertex(0,"根",PATH),new Vertex(1,"左",ACTIVE),new Vertex(2,"右",DONE));
        var edges = List.of(new Edge(0,2,"R",true,NORMAL),new Edge(0,1,"L",true,PATH),new Edge(2,0,"L",true,NORMAL));
        var tree = new Network("树",Shape.TREE,vertices,edges,Map.of());
        var cfg = new Block.Settings();
        var plain = new Forest(tree,"T",cfg);
        assertEquals(3,plain.centers.size());
        assertTrue(plain.centers.get(1) < plain.centers.get(2));
        cfg.folded.add(new Block.NodeKey("T",0));
        var folded = new Forest(tree,"T",cfg);
        assertEquals(Set.of(0),folded.centers.keySet());
        assertEquals(3,tree.nodes().size());
    }

    @Test void graphViewsAndLargeTablesRemainInteractive() throws Exception {
        onFx(() -> {
            var vertices = List.of(new Vertex(0,"0",ACTIVE), new Vertex(1,"1",DONE),new Vertex(2,"2",NORMAL));
            var edges = List.of(new Edge(0,1,"0",true,ACTIVE),new Edge(1,0,"6",true,NORMAL),
                    new Edge(1,2,"5",false,PATH),new Edge(0,0,"3",true,NORMAL));
            var view = view(380,240);
            view.setReduced(true);
            for (Shape shape : Shape.values()) {
                view.show(new Board(List.of(),List.of(new Network("N",shape,vertices,edges,Map.of("p",0))),List.of()),false);
                assertTrue(Arrays.stream(pixels(view)).distinct().limit(50).count()>=50);
                if (shape == Shape.GRAPH) {
                    Set<Integer> states = new HashSet<>();
                    for (int mode=0;mode<3;mode++) { view.setGraphView(mode); states.add(Arrays.hashCode(pixels(view))); }
                    assertEquals(3,states.size());
                    view.setGraphView(0);
                }
            }
            for (Kind k : Kind.values()) {
                var test = new Lane("测试",k,List.of("-1","0","23"),Map.of("i",1),0,3,
                        List.of(1),List.of(),List.of(0),-1,-1);
                view.show(new Board(List.of(test),List.of(),List.of()),true);
            }
            var grid = new Grid("dp",64,128,Collections.nCopies(8192,"0"),8191,List.of(8190,8063),List.of());
            view.show(new Board(List.of(),List.of(),List.of(grid)),false);
            view.focusActive();
            assertTrue(Arrays.stream(pixels(view)).distinct().limit(50).count()>=50);
            view.show(new Board(List.of(),List.of(),List.of(new Grid("空",0,0,List.of(),-1,List.of(),List.of()))),false);
        });
    }
    private static Block.Plan plan(Board board) {
        return new Block.Plan(board, 560, 360, new Block.Settings());
    }

    private static int[] render(Block.Plan target, Block.Plan source, double fraction) {
        var canvas = new Canvas(560, 360);
        var ink = new Ink(canvas.getGraphicsContext2D(), false);
        target.paint(ink, source, fraction, 0, 0, 560, 360, true);
        return pixels(canvas);
    }

    private static Board swap(Kind kind, boolean before, boolean marker) {
        return new Board(List.of(new Lane("值", kind, before ? List.of("1","2") : List.of("2","1"),
                Map.of(), -1, -1, List.of(0,1), List.of(), List.of(), marker ? 0 : -1, marker ? 1 : -1)),
                List.of(), List.of());
    }

    @Test void reverseAndInterruptedSwapsRetainArrayAndHeapGeometry() throws Exception {
        onFx(() -> {
            for (Kind kind : List.of(ARRAY, Kind.HEAP)) {
                var before = plan(swap(kind, true, false));
                var after = plan(swap(kind, false, true));
                int[] forward = render(after, before, .5);
                int[] backward = render(plan(swap(kind, true, false)), plan(swap(kind, false, true)), .5);
                assertArrayEquals(forward, backward, kind.name());
                int[] live = render(after, before, .37);
                int[] resumed = render(plan(swap(kind, false, false)), after, 0);
                assertArrayEquals(live, resumed, "中途中断时应从实际显示坐标继续 " + kind);
            }
            var a = new Lane("a", ARRAY, List.of("2","1","3"), Map.of(),-1,-1,List.of(),List.of(),List.of(),0,1);
            var b = new Lane("a", ARRAY, List.of("2","3","1"), Map.of(),-1,-1,List.of(),List.of(),List.of(),1,2);
            assertEquals(new Block.Move(1,2,true), Block.Move.between(b,a));
            assertEquals(new Block.Move(1,2,false), Block.Move.between(a,b));
        });
    }

    @Test void realPulsesMoveAndAnInFlightSpeedChangeNeverRewinds() throws Exception {
        var observed = new CompletableFuture<Void>();
        Platform.runLater(() -> {
            var board = view(560, 360);
            board.setDurationMillis(1200);
            board.show(swap(ARRAY, true, false), false);
            board.show(swap(ARRAY, false, true), true);
            new AnimationTimer() {
                double prior;
                int[] middle;
                Point2D held;
                @Override public void handle(long now) {
                    try {
                        double progress = board.transitionProgress();
                        assertTrue(progress >= prior && progress <= 1);
                        prior = progress;
                        if (board.isAnimating()) {
                            if (middle == null && progress > .1) {
                                middle = pixels(board);
                                board.zoom(1.1);
                                Point2D start = board.origin();
                                drag(board,new Point2D(60,34),new Point2D(107,64));
                                held = board.origin();
                                assertEquals(start.add(47,30),held);
                                assertTrue(board.isAnimating());
                                assertEquals(progress, board.transitionProgress());
                                board.setDurationMillis(230);
                            }
                            return;
                        }
                        assertEquals(1., progress);
                        assertEquals(held,board.origin());
                        assertNotNull(middle);
                        assertFalse(Arrays.equals(middle, pixels(board)));
                        board.show(swap(ARRAY, true, false), true);
                        assertTrue(board.isAnimating());
                        board.setReduced(true);
                        assertFalse(board.isAnimating());
                        assertEquals(1., board.transitionProgress());
                        stop(); observed.complete(null);
                    } catch (Throwable ex) { stop(); observed.completeExceptionally(ex); }
                }
            }.start();
        });
        observed.get(20, TimeUnit.SECONDS);
    }

    private static Point2D locate(Block.Plan plan, Predicate<VisualBoard.Selection> predicate) {
        double scale = Block.clamp(Math.min(560 / plan.width, 360 / plan.height), .76, 1);
        double left = (plan.width - 560 / scale) / 2, top = (plan.height - 360 / scale) / 2;
        for (int y = 10; y < 350; y += 3) for (int x = 10; x < 550; x += 3) {
            var hit = plan.hit(left + x / scale, top + y / scale, left, left + 560 / scale, true);
            if (hit != null && hit.selection() != null && predicate.test(hit.selection())) return new Point2D(x,y);
        }
        throw new AssertionError("找不到可点击元素");
    }

    private static void mouse(VisualBoard view, EventType<MouseEvent> type, Point2D p, int count) {
        var canvas = view.getChildrenUnmodifiable().getFirst();
        double x = p.getX(), y = p.getY();
        canvas.fireEvent(new MouseEvent(type, x,y,x,y, MouseButton.PRIMARY, count, false,false,false,false,
                type != MouseEvent.MOUSE_RELEASED, false,false,false,false,false, new PickResult(canvas,x,y)));
    }

    private static void drag(VisualBoard view, Point2D start, Point2D end) {
        mouse(view, MouseEvent.MOUSE_PRESSED, start, 1);
        mouse(view, MouseEvent.MOUSE_DRAGGED, end, 1);
        mouse(view, MouseEvent.MOUSE_RELEASED, end, 1);
    }

    private static void click(VisualBoard view, Point2D p, int count) {
        mouse(view, MouseEvent.MOUSE_PRESSED, p, count);
        mouse(view, MouseEvent.MOUSE_RELEASED, p, count);
    }

    private static Point2D hitAt(VisualBoard view, Predicate<Block.Hit> find) {
        for (int y = 5; y < 350; y += 3) for (int x = 5; x < 550; x += 3) {
            var hit = view.hit(x, y);
            if (hit != null && find.test(hit)) return new Point2D(x, y);
        }
        throw new AssertionError("未找到可复制的画布元素");
    }

    @Test void copyTakesCellAndGraphDetailsFromTheFrameThatOpenedTheMenu() throws Exception {
        onFx(() -> {
            var view = view(560, 360);
            view.setDurationMillis(700);
            var selected = new ArrayList<VisualBoard.Selection>();
            var copied = new ArrayList<String>();
            view.setOnSelection(selected::add);
            var grid = new Grid("dp", 2, 2, List.of("0","1","2","3"), 3, List.of(1,2), List.of(0,2,3));
            var graph = twoVertices(ACTIVE);
            for (var model : List.of(binary(), new Board(List.of(), List.of(), List.of(grid)), graph)) {
                view.resetView();
                view.show(model, false);
                view.zoom(1.1);
                if (model == graph) {
                    var a = centerOf(view, 0);
                    drag(view, a, a.add(45, 5));
                }
                for (boolean edge : model == graph ? List.of(false,true) : List.of(false)) {
                    var p = hitAt(view, hit -> model == graph
                            ? hit.selection() != null && edge == (hit.selection().toId() != null)
                            : hit.info().contains(" = "));
                    var info = view.hit(p.getX(), p.getY()).info();
                    var before = pixels(view);
                    var menu = view.copyMenu(p.getX(), p.getY(), copied::add);
                    assertEquals(2, menu.getItems().size());
                    assertEquals(model == graph ? edge ? "复制边信息" : "复制节点信息" : "复制此处信息",
                            menu.getItems().getFirst().getText());
                    assertArrayEquals(before, pixels(view));
                    view.show(Board.EMPTY, true);
                    assertTrue(view.isAnimating());
                    copied.clear();
                    menu.getItems().getFirst().fire();
                    menu.getItems().getLast().fire();
                    assertEquals(List.of(info, BoardText.render(model)), copied);
                    assertTrue(view.isAnimating());
                    assertTrue(selected.isEmpty());
                    view.show(model, false);
                }
            }
        });
    }

    @Test void blankContextMenuKeepsPannedViewAndCopiesAllDataIncludingOffscreenValues() throws Exception {
        onFx(() -> {
            var view = view(560, 360);
            var copied = new ArrayList<String>();
            assertTrue(view.copyMenu(5,5,copied::add).getItems().getFirst().isDisable());
            var values = new ArrayList<>(Collections.nCopies(300,"0"));
            values.set(299,"远端数值");
            var row = new Lane("数组 A", ARRAY, values, Map.of("i", 0), 0, 4,
                    List.of(0), List.of(1), List.of(2,3), 0, 3);
            var grid = new Grid("dp", 2, 2, List.of("0","1","2","3"), 3, List.of(1,2), List.of(0,2,3));
            var net = new Network("图", Shape.GRAPH,
                    List.of(new Vertex(1,"甲",ACTIVE),new Vertex(2,"乙",NORMAL)),
                    List.of(new Edge(1,2,"7",true,PATH),new Edge(1,2,"0",false,NORMAL)), Map.of("u",1));
            var model = new Board(List.of(row, new Lane("文本",Kind.STRING,List.of("a"," ","b"))),
                    List.of(net), List.of(grid));
            view.show(model,false);
            view.zoom(1.35);
            var blank = new Point2D(4,4);
            assertNull(view.hit(4,4));
            drag(view, blank, blank.add(28,37));
            assertNull(view.hit(4,4));
            var pan = view.origin();
            var canvas = view.getChildrenUnmodifiable().getFirst();
            assertNotNull(canvas.getOnContextMenuRequested());
            for (var type : List.of(MouseEvent.MOUSE_PRESSED, MouseEvent.MOUSE_RELEASED))
                canvas.fireEvent(new MouseEvent(type, 4,4,4,4, MouseButton.SECONDARY,2,
                        false,false,false,false,false,false,type == MouseEvent.MOUSE_PRESSED,
                        false,true,true,new PickResult(canvas,4,4)));
            var menu = view.copyMenu(4,4,copied::add);
            assertEquals(1, menu.getItems().size());
            assertEquals("复制当前画布数据", menu.getItems().getFirst().getText());
            assertEquals(pan, view.origin());
            assertEquals(1.35, view.getZoom(), 1e-8);
            view.show(binary(), false);
            menu.getItems().getFirst().fire();
            assertEquals(1,copied.size());
            var data = copied.getFirst();
            for (String expected : List.of("数组 A", "远端数值", "i = 0", "[0, 4)", "0 ↔ 3", "a b", "dp · 2 × 2",
                    "[1]  [2, 3]", "(0, 1)  (1, 0)", "(0, 0) → (1, 0) → (1, 1)", "#1  甲  [当前]",
                    "u = #1", "#1 → #2  7  [路径]", "#1 — #2  0")) assertTrue(data.contains(expected), expected);
            assertFalse(data.contains("nums"));
        });
    }

    @Test void actualMouseEventsSelectEdgesAndVerticesButDoNotSelectOnDrag() throws Exception {
        onFx(() -> {
            var view = view(560, 360);
            view.setReduced(true);
            var selected = new ArrayList<VisualBoard.Selection>();
            view.setOnSelection(selected::add);
            for (var shape : List.of(Shape.TREE, Shape.LIST, Shape.GRAPH)) {
                var network = new Network("关系", shape, List.of(new Vertex(4,"顶点",ACTIVE),new Vertex(7,"右",NORMAL)),
                        List.of(new Edge(4,7,shape == Shape.TREE ? "R" : "next",true,ACTIVE)),Map.of());
                var model = new Board(List.of(),List.of(network),List.of());
                view.resetView(); view.show(model, false); selected.clear();
                int[] initial = pixels(view);
                var scene = plan(model);
                var vertex = locate(scene, s -> s.nodeId() == 4 && s.toId() == null);
                var edge = locate(scene, s -> s.toId() != null);
                click(view, vertex, 1); click(view, edge, 1);
                assertEquals(2, selected.size());
                assertEquals(new VisualBoard.Selection("关系",4,null,"顶点"), selected.getFirst());
                assertEquals(7, selected.getLast().toId());
                assertArrayEquals(initial, pixels(view));
                if (shape == Shape.TREE) {
                    click(view, vertex, 2);
                    assertFalse(Arrays.equals(initial, pixels(view)));
                    view.expandAll(); assertArrayEquals(initial, pixels(view));
                }
                drag(view, vertex, vertex.add(64, 16));
                assertEquals(2, selected.size());
                assertFalse(Arrays.equals(initial, pixels(view)));
                view.resetView(); assertArrayEquals(initial, pixels(view));
            }
        });
    }

    @Test void longValuesAndLargeCompanionsStayReachable() throws Exception {
        onFx(() -> {
            String big = String.valueOf(Long.MIN_VALUE);
            assertTrue(Ink.tokenWidth(big) + 1 >= Ink.valueWidth(big,12,true,180));
            var values = new ArrayList<>(Collections.nCopies(1000,"7")); values.set(750, big);
            var source = new Lane("nums", ARRAY, values, Map.of("i",750), -1,-1,List.of(750),List.of(),List.of(),-1,-1);
            var stack = new Lane("待解决 · 下标", Kind.STACK, List.of("0","750"));
            var board = new Board(List.of(source,stack),List.of(),List.of());
            var node = view(560, 360); node.setReduced(true); node.show(board,false);
            int[] initial = pixels(node);
            drag(node,new Point2D(10,356),new Point2D(552,356));
            assertFalse(Arrays.equals(initial,pixels(node)));
            node.focusActive(); assertArrayEquals(initial,pixels(node));
            var plan = plan(board);
            var top = plan.blocks.get(1);
            var hit = top.hit(top.focus.getX(),top.focus.getY());
            assertTrue(hit.info().contains("栈顶") && hit.info().contains(big));
            var cfg = new Block.Settings();
            var graph = new Network("多重边", Shape.GRAPH,
                    List.of(new Vertex(1,"A",NORMAL),new Vertex(2,"B",NORMAL)),
                    List.of(new Edge(1,2,"7",true,NORMAL),new Edge(1,2,"0",true,ACTIVE)),Map.of());
            cfg.graphView = 2;
            var matrix = NetworkBlock.build("matrix",graph,cfg,560,360);
            assertTrue(matrix.hit(matrix.focus.getX(),matrix.focus.getY()).info().endsWith("7/0"));
        });
    }
    @Test void rootThemeAndPlainAndModifiedWheelsAreHandledByTheCanvas() throws Exception {
        onFx(() -> {
            VisualBoard board = view(560,360);
            board.show(binary(),false);
            var classes = board.getScene().getRoot().getStyleClass();
            int[] dark = pixels(board);
            assertEquals(0xff191f2a,dark[0]);
            classes.add("light");
            int[] white = pixels(board);
            assertEquals(0xffffffff,white[0]);
            classes.add("beige");
            board.setLight(true);
            int[] paper = pixels(board);
            assertEquals(0xfffbf5e7,paper[0]);
            classes.remove("beige");
            assertArrayEquals(white,pixels(board));
            classes.remove("light");
            assertArrayEquals(dark,pixels(board));
            board.setBeige(true);
            assertArrayEquals(paper,pixels(board));
            var canvas = board.getChildrenUnmodifiable().getFirst();
            for (boolean control : List.of(false,true)) {
                double old = board.getZoom();
                canvas.fireEvent(new ScrollEvent(ScrollEvent.SCROLL,280,180,280,180,false,control,false,false,
                        false,false,0,40,0,40, ScrollEvent.HorizontalTextScrollUnits.NONE,0,
                        ScrollEvent.VerticalTextScrollUnits.NONE,0,0,new PickResult(canvas,280,180)));
                assertTrue(board.getZoom() > old);
            }
        });
    }
    @Test void blankDragAndDoubleClickAtBothScalesPreserveTheViewportAcrossRapidSteps() throws Exception {
        onFx(() -> {
            VisualBoard view = view(560,360);
            view.setDurationMillis(720);
            var canvas = view.getChildrenUnmodifiable().getFirst();
            var first = swap(ARRAY,true,false);
            view.show(first,false);
            int[] initial = pixels(view);
            for (double zoom : new double[]{1,1.7}) {
                view.zoom(zoom);
                Point2D blank = new Point2D(52,28), delta = new Point2D(76,41);
                assertNull(view.hit(blank.getX(),blank.getY()));
                mouse(view,MouseEvent.MOUSE_MOVED,blank,0);
                assertEquals(javafx.scene.Cursor.OPEN_HAND,canvas.getCursor());
                var before = view.origin();
                double scale = view.liveScale();
                int[] atZoom = pixels(view);
                drag(view,blank,blank.add(delta));
                assertEquals(before.add(delta),view.origin());
                assertEquals(scale,view.liveScale());
                assertFalse(Arrays.equals(atZoom,pixels(view)));
                var pan = view.origin();
                for (int i=0; i<7; i++) {
                    view.show(i%2 == 0 ? swap(ARRAY,false,true) : first,true);
                    assertTrue(view.isAnimating());
                    assertEquals(pan,view.origin());
                    assertEquals(scale,view.liveScale());
                    assertEquals(zoom,view.getZoom(),1e-8);
                }
                view.setReduced(true);
                assertEquals(pan,view.origin());
                assertNull(view.hit(16,16));
                click(view,new Point2D(16,16),2);
                assertEquals(1.,view.getZoom());
                view.show(first,false);
                assertArrayEquals(initial,pixels(view));
                view.setReduced(false);
            }
        });
    }

    private static Point2D centerOf(VisualBoard view, int id) {
        int l=560, r=0, t=360, b=0;
        for (int y=2;y<358;y+=3) for (int x=2;x<558;x+=3) {
            var hit = view.hit(x,y);
            if (hit == null || hit.selection() == null || hit.selection().toId() != null
                    || hit.selection().nodeId() != id) continue;
            l = Math.min(l,x); r = Math.max(r,x);
            t = Math.min(t,y); b = Math.max(b,y);
        }
        assertTrue(l < r && t < b, "顶点应在可见区域内");
        return new Point2D((l+r)/2.,(t+b)/2.);
    }

    private static Board twoVertices(Mark mark) {
        var graph = new Network("图",Shape.GRAPH,List.of(new Vertex(0,"A",mark),new Vertex(1,"B",NORMAL)),
                List.of(new Edge(0,1,"4",true,mark)),Map.of());
        return new Board(List.of(),List.of(graph),List.of());
    }

    @Test void vertexDragIsLocalAtBothScalesAndKeepsAnimating() throws Exception {
        onFx(() -> {
            VisualBoard view = view(560,360);
            view.setDurationMillis(760);
            Board graph = twoVertices(NORMAL);
            var selected = new ArrayList<VisualBoard.Selection>();
            view.setOnSelection(selected::add);
            for (double zoom : new double[]{1,1.35}) {
                view.resetView(); view.show(graph,false);
                var normal = pixels(view);
                view.zoom(zoom);
                var oldOrigin = view.origin();
                var a = centerOf(view,0); var b = centerOf(view,1);
                view.show(twoVertices(ACTIVE),true);
                var target = a.add(75,-24);
                drag(view,a,target);
                assertTrue(view.isAnimating());
                assertTrue(selected.isEmpty());
                assertEquals(oldOrigin,view.origin());
                assertTrue(centerOf(view,0).distance(target) < 4);
                assertEquals(b,centerOf(view,1));
                view.show(graph,true);
                view.setReduced(true);
                assertTrue(centerOf(view,0).distance(target) < 4);
                assertEquals(b,centerOf(view,1));
                click(view,new Point2D(16,16),2);
                assertArrayEquals(normal,pixels(view));
                view.setReduced(false);
            }
        });
    }

    @Test void insertAndDeleteHaveDistinctIntermediatePoses() throws Exception {
        onFx(() -> {
            for (Kind kind : List.of(Kind.STACK,Kind.QUEUE,Kind.DEQUE)) {
                var a = new Board(List.of(new Lane("序列",kind,List.of("7","2"))),List.of(),List.of());
                var b = new Board(List.of(new Lane("序列",kind,List.of("7","2","8"))),List.of(),List.of());
                checkMotion(a,b); checkMotion(b,a);
            }
            var head = new Vertex(0,"dummy",FOCUS);
            var node = new Vertex(1,"8",ACTIVE);
            var nil = new Vertex(-1,"null",MUTED);
            var a = new Board(List.of(),List.of(new Network("链表",Shape.LIST,List.of(head,nil),
                    List.of(new Edge(0,-1,"next",true,NORMAL)),Map.of())),List.of());
            var b = new Board(List.of(),List.of(new Network("链表",Shape.LIST,List.of(head,node,nil),
                    List.of(new Edge(0,1,"next",true,NORMAL),new Edge(1,-1,"next",true,ACTIVE)),Map.of("node",1))),List.of());
            checkMotion(a,b); checkMotion(b,a);
        });
    }

    private static Lane lane(Kind kind, int active, int dependency, String... values) {
        Map<String,Integer> ptr = kind != ARRAY ? Map.of() : dependency < 0 ?
                Map.of("源",active,"j",1) : Map.of("j",active);
        return new Lane("a",kind,List.of(values),ptr,-1,-1,List.of(active),List.of(),
                dependency < 0 ? List.of() : List.of(dependency),-1,-1);
    }

    @Test void arrayCopyMovesOneValueWithoutInventingTransfersForOtherDependencies() throws Exception {
        onFx(() -> {
            var before = lane(ARRAY,0,-1,"17","·");
            var after = lane(ARRAY,1,0,"17","17");
            assertEquals(new RowBlock.Transfer(0,1,false),RowBlock.Transfer.between(before,after));
            assertEquals(new RowBlock.Transfer(0,1,true),RowBlock.Transfer.between(after,before));
            var left = lane(ARRAY,0,1,"4","4");
            assertEquals(new RowBlock.Transfer(1,0,false),RowBlock.Transfer.between(lane(ARRAY,1,-1,"9","4"),left));
            assertNotNull(RowBlock.Transfer.between(lane(ARRAY,1,-1,"4","4"),left));
            assertNull(RowBlock.Transfer.between(after,after));
            var inserted = new Lane("a",ARRAY,after.values(),Map.of("p",0),-1,-1,
                    List.of(0),List.of(),List.of(),-1,-1);
            assertNull(RowBlock.Transfer.between(after,inserted),"插入相同值时不能误判成撤销刚才的移动");
            assertNull(RowBlock.Transfer.between(inserted,after));
            assertNull(RowBlock.Transfer.between(lane(Kind.DP,0,-1,"17","9"),lane(Kind.DP,1,0,"17","17")));
            assertNull(RowBlock.Transfer.between(before,lane(ARRAY,1,0,"17","19")));
            assertNull(RowBlock.Transfer.between(before,lane(ARRAY,1,2,"17","17")));
            for (boolean bars : List.of(false,true)) {
                var settings = new Block.Settings();
                settings.bars = bars;
                var a = new Block.Plan(new Board(List.of(before),List.of(),List.of()),560,360,settings);
                var b = new Block.Plan(new Board(List.of(after),List.of(),List.of()),560,360,settings);
                assertEquals(a.height,b.height,"预留位置不能导致柱图突然切回方块");
                if (bars) assertTrue(a.height > 280);
                for (var first : List.of(a,b)) {
                    var second = first == a ? b : a;
                    int[] middle = render(second,first,.5);
                    assertTrue(Arrays.stream(middle).filter(px -> px == 0xff2a394e).count() > 80,
                            "中途必须有位于源与目的之间的独立值");
                    assertEquals(0, Arrays.stream(render(second,null,1)).filter(px -> px == 0xff2a394e).count());
                }
            }
        });
    }

    @Test void twoShortHeapsFitSideBySideWithTheirOwnArraysAndReachableRoots() throws Exception {
        onFx(() -> {
            var input = new Lane("数据流",ARRAY,List.of("1","2","3"));
            var low = lane(Kind.HEAP,0,-1,"2","1");
            var high = lane(Kind.HEAP,0,-1,"3");
            var output = new Lane("中位数",Kind.RESULT,List.of("1.0","1.5","2.0"));
            var layout = plan(new Board(List.of(input,low,high,output),List.of(),List.of()));
            assertEquals(3,layout.blocks.size());
            assertTrue(layout.height * .76 <= 360 && layout.width <= 560);
            render(layout,null,1);
            Point2D l = locate(layout,s -> s.nodeId() == 0 && s.label().equals("2"));
            Point2D r = locate(layout,s -> s.nodeId() == 0 && s.label().equals("3"));
            assertTrue(l.getX()+80 < r.getX());
            assertEquals(l.getY(),r.getY(),3);
            var huge = new Lane("更多",Kind.HEAP,Collections.nCopies(50,"-2147483648"));
            var wide = plan(new Board(List.of(input,low,huge,output),List.of(),List.of()));
            assertTrue(wide.width > 560 && wide.blocks.size() > 3);
            render(wide,layout,.5);
        });
    }

    @Test void hashOverwriteChangesTheValueWhileItsKeyStaysStill() throws Exception {
        onFx(() -> {
            var a = new Board(List.of(lane(Kind.HASH,0,-1,"42=1")),List.of(),List.of());
            var b = new Board(List.of(lane(Kind.HASH,0,-1,"42=9")),List.of(),List.of());
            var from = plan(a); var to = plan(b);
            var first = render(from,null,1);
            var middle = render(to,from,.45);
            var last = render(to,null,1);
            assertFalse(Arrays.equals(first,middle));
            assertFalse(Arrays.equals(last,middle));
            int keyEnd = 560 * 78;
            assertArrayEquals(Arrays.copyOf(first,keyEnd),Arrays.copyOf(middle,keyEnd));
            assertArrayEquals(Arrays.copyOf(first,keyEnd),Arrays.copyOf(last,keyEnd));
        });
    }

    @Test void bypassingABucketEntryKeepsTheChainAtTheSameHeight() throws Exception {
        onFx(() -> {
            var heads = lane(Kind.HASH,1,-1,"0=∅","1=1");
            var pairs = lane(Kind.HASH,1,-1,"1=10","6=60","11=110");
            var vertices = List.of(new Vertex(1,"1=10",FOCUS),new Vertex(2,"6=60",ACTIVE),
                    new Vertex(3,"11=110",NORMAL));
            var pointers = Map.of("prev",1,"p",2);
            var next = new Edge(2,3,"",true,NORMAL);
            var old = new Network("桶内链表",Shape.LIST,vertices,
                    List.of(new Edge(1,2,"",true,ACTIVE),next),pointers);
            var bypass = new Network("桶内链表",Shape.LIST,vertices,
                    List.of(new Edge(1,3,"",true,ACTIVE),next),pointers);
            var a = plan(new Board(List.of(heads,pairs),List.of(old),List.of()));
            var b = plan(new Board(List.of(heads,pairs),List.of(bypass),List.of()));
            assertEquals(a.focus,b.focus);
            assertEquals(a.height,b.height);
            assertFalse(Arrays.equals(render(b,a,.4),render(b,null,1)));
        });
    }

    @Test void duplicateDequeEntriesUseTheActualEndOnForwardAndReverseSteps() {
        var one = lane(Kind.DEQUE,0,-1,"2");
        var first = lane(Kind.DEQUE,0,-1,"2","2");
        var last = lane(Kind.DEQUE,1,-1,"2","2");
        assertTrue(RowBlock.frontChange(first,one));
        assertTrue(RowBlock.frontChange(one,first));
        assertFalse(RowBlock.frontChange(last,one));
        assertFalse(RowBlock.frontChange(one,last));
        assertTrue(RowBlock.frontChange(lane(Kind.QUEUE,0,-1,"7","7"),lane(Kind.QUEUE,0,-1,"7")));
        assertFalse(RowBlock.frontChange(lane(Kind.STACK,1,-1,"7","7"),lane(Kind.STACK,0,-1,"7")));
    }

    @Test void overlappingPrevAndNextRemainDistinctSelectableArrowsDuringReversal() throws Exception {
        onFx(() -> {
            var next = new Edge(1,0,"next",true,ACTIVE);
            var prev = new Edge(1,0,"prev",true,ACTIVE);
            var list = new Network("双向链表",Shape.LIST,List.of(new Vertex(0,"3",FOCUS),new Vertex(1,"6",ACTIVE)),
                    List.of(prev,next),Map.of("prev",0,"cur",1));
            var routes = new EdgeRoutes(list);
            assertTrue(routes.row(prev) >= 0);
            assertEquals(-1, routes.row(next));
            var p = plan(new Board(List.of(),List.of(list),List.of()));
            render(p,null,1);
            var back = locate(p,s -> s.nodeId() == 1 && Objects.equals(s.toId(),0) && s.label().equals("prev"));
            var ahead = locate(p,s -> s.nodeId() == 1 && Objects.equals(s.toId(),0) && s.label().equals("next"));
            assertTrue(back.distance(ahead) > 12);
        });
    }

    private static void checkMotion(Board from,Board to) {
        var a = plan(from); var b = plan(to);
        var states = new HashSet<Integer>();
        for (double fraction : new double[]{0,.28,.62,1})
            states.add(Arrays.hashCode(render(b,a,fraction)));
        assertEquals(4,states.size());
    }
}
