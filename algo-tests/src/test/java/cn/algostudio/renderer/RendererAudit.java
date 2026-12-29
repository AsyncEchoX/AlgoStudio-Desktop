package cn.algostudio.renderer;

import cn.algostudio.core.Board;
import cn.algostudio.core.Example;
import cn.algostudio.core.Lesson;
import cn.algostudio.core.Trace;
import cn.algostudio.library.Catalog;
import javafx.application.Platform;
import javafx.scene.Scene;
import javafx.scene.canvas.Canvas;
import javafx.scene.image.WritableImage;
import javafx.scene.layout.StackPane;

import java.io.PrintWriter;
import java.io.StringWriter;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.FutureTask;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;

/**
 * Standalone JavaFX regression entry point. Never starts a Stage or shares the UI test process.
 * Draws every example, including reverse playback and interruptions, using the production renderer.
 */
public final class RendererAudit {
    private static volatile long lastSnapshot;

    private static String awaitReport(FutureTask<String> task) throws Exception {
        // The number of frames varies widely by lesson. Keep a slow but progressing
        // software renderer alive, and fail promptly if it stops producing snapshots.
        long started = System.nanoTime();
        for (;;) {
            try {
                return task.get(5, TimeUnit.MINUTES);
            } catch (TimeoutException stillRunning) {
                long now = System.nanoTime();
                if (now - lastSnapshot > TimeUnit.MINUTES.toNanos(10))
                    throw new TimeoutException("No renderer snapshot in ten minutes");
                if (now - started > TimeUnit.HOURS.toNanos(6))
                    throw new TimeoutException("Renderer audit exceeded six hours");
            }
        }
    }
    private record Surface(String title, int width, int height, boolean bars, int graphView,
                           boolean light, boolean beige) {}

    private static final List<Surface> SURFACES = List.of(
            new Surface("黑色 · 拓扑", 560, 360, false, 0, false, false),
            new Surface("白色 · 柱图与邻接表", 320, 220, true, 1, true, false),
            new Surface("米色 · 邻接矩阵", 900, 540, false, 2, true, true));

    private static final class Counts {
        long samples, frames, layouts, paints, hits, snapshots;

        void add(Counts other) {
            samples += other.samples;
            frames += other.frames;
            layouts += other.layouts;
            paints += other.paints;
            hits += other.hits;
            snapshots += other.snapshots;
        }

        @Override public String toString() {
            return samples + " 个样例，" + frames + " 帧，" + layouts + " 次布局，" + paints + " 次绘制，"
                    + hits + " 次焦点命中，" + snapshots + " 次快照";
        }
    }

    private final Surface surface;
    private final Counts counts = new Counts();
    private final Canvas canvas;
    private final WritableImage image;
    private final Ink ink;
    private final Block.Settings settings = new Block.Settings();
    private String context = "初始化";

    private RendererAudit(Surface surface) {
        this.surface = surface;
        canvas = new Canvas(surface.width, surface.height);
        var root = new StackPane(canvas);
        new Scene(root, surface.width, surface.height);
        root.applyCss();
        root.layout();
        image = new WritableImage(surface.width, surface.height);
        ink = new Ink(canvas.getGraphicsContext2D(), surface.light, surface.beige);
        settings.bars = surface.bars;
        settings.graphView = surface.graphView;
    }

    private Block.Plan layout(Board board) {
        var plan = new Block.Plan(board, surface.width, surface.height, settings);
        counts.layouts++;
        if (plan.width <= 0 || plan.height <= 0 || !Double.isFinite(plan.width + plan.height))
            throw new AssertionError("画布尺寸不合法");
        if (plan.focus != null) {
            double x = plan.focus.getX(), y = plan.focus.getY();
            if (!(x >= 0 && y >= 0 && x <= plan.width && y <= plan.height))
                throw new AssertionError("焦点超出画布 " + plan.focus);
        }
        return plan;
    }

    private void checkFocus(Block.Plan plan, double left, double top, double right, double bottom) {
        // A short companion row can be pinned independently of the widest row. Locate the actual
        // displayed cell or node using the same offsets captured when the user begins to pan.
        plan.hold(left, right);
        for (Block block : plan.blocks) {
            if (block.focus == null || !block.focus.add(block.left, block.top).equals(plan.focus)) continue;
            double x = settings.held.get(block.key) + block.focus.getX(), y = plan.focus.getY();
            if (!(x >= left - 1 && x <= right + 1 && y >= top - 1 && y <= bottom + 1))
                throw new AssertionError(block.key + " 的焦点在当前视口外，坐标 (" + x + ", " + y + ")");
            if (plan.hit(x, y, left, right, true) == null)
                throw new AssertionError(block.key + " 的焦点无法命中，坐标 (" + x + ", " + y + ")");
            counts.hits++;
            return;
        }
        throw new AssertionError("没有找到当前焦点对应的结构");
    }

    private void paint(Block.Plan target, Block.Plan before, double fraction) {
        double w = surface.width, h = surface.height;
        double scale = Block.clamp(Math.min(w / target.width, h / target.height), .76, 1);
        double x = (w - target.width * scale) / 2, y = (h - target.height * scale) / 2;
        if (target.focus != null) {
            if (x < 0) x = Block.clamp(w / 2 - target.focus.getX() * scale, 2 * x, 0);
            if (y < 0) y = Block.clamp(h / 2 - target.focus.getY() * scale, 2 * y, 0);
        } else {
            x = Math.max(0, x);
            y = Math.max(0, y);
        }
        double left = -x / scale, top = -y / scale, right = (w - x) / scale, bottom = (h - y) / scale;
        var gc = ink.gc;
        gc.setFill(ink.bg);
        gc.fillRect(0, 0, w, h);
        gc.save();
        gc.translate(x, y);
        gc.scale(scale, scale);
        target.paint(ink, before, fraction, left, top, right, bottom, true);
        gc.restore();
        counts.paints++;
        if (fraction == 1 && target.focus != null) checkFocus(target, left, top, right, bottom);
        // Periodically flush the JavaFX command buffer. Reuse one image per viewport.
        if (counts.paints % 128 == 0) snapshot();
    }

    private void snapshot() {
        canvas.snapshot(null, image);
        counts.snapshots++;
        lastSnapshot = System.nanoTime();
    }

    private void sample(Lesson lesson, Example example, int index) throws Exception {
        String id = lesson.id() + " 的第 " + index + " 个样例";
        context = id;
        settings.clear();
        Trace trace = lesson.algorithm().run(example.input());
        if (trace.size() < 1 || !example.expected().equals(trace.result()))
            throw new AssertionError("课程未产生步骤或结果与样例不符");
        counts.samples++;
        for (int i = 0; i < trace.size(); i++) {
            var event = trace.at(i);
            context = id + "，第 " + event.number() + " 步 " + event.op() + "，源码第 " + event.line() + " 行";
            counts.frames++;
            var now = layout(event.board());
            if (i > 0) {
                var prev = layout(trace.at(i - 1).board());
                paint(prev, now, .62);
                paint(prev, null, 1);
                paint(now, prev, .38);
            }
            if (i % 7 == 0 && i + 1 < trace.size()) {
                var next = layout(trace.at(i + 1).board());
                paint(next, now, .15);
            }
            paint(now, null, 1);
        }
        snapshot();
    }

    private void sweep() {
        try {
            int courses = 0;
            for (Lesson lesson : Catalog.all()) {
                int i = 0;
                if (lesson.examples().isEmpty()) throw new AssertionError(lesson.id() + " 缺少样例");
                for (Example example : lesson.examples()) sample(lesson, example, ++i);
                if (++courses % 50 == 0 || courses == Catalog.all().size()) {
                    System.out.printf("Rendered %dx%d, %d/%d courses, %d samples, %d frames%n",
                            surface.width, surface.height, courses, Catalog.all().size(), counts.samples, counts.frames);
                }
            }
        } catch (Throwable problem) {
            throw new AssertionError(surface.title + " " + surface.width + "×" + surface.height + "，" + context, problem);
        }
    }

    private static String audit() {
        var out = new StringBuilder("AlgoStudio 全库画布回归\n");
        var total = new Counts();
        if (Catalog.all().isEmpty()) throw new AssertionError("算法库为空");
        long samples = 0, frames = 0;
        for (var surface : SURFACES) {
            var check = new RendererAudit(surface);
            check.sweep();
            if (samples == 0) {
                samples = check.counts.samples;
                frames = check.counts.frames;
                out.append(Catalog.all().size()).append(" 课，").append(samples).append(" 个样例，")
                        .append(frames).append(" 个原始步骤\n\n");
            } else if (samples != check.counts.samples || frames != check.counts.frames) {
                throw new AssertionError("不同画布尺寸下的课程样例数量或步骤数不一致");
            }
            total.add(check.counts);
            out.append(surface.title).append("  ").append(surface.width).append("×").append(surface.height)
                    .append("  ").append(check.counts).append('\n');
        }
        return out.append("\n合计  ").append(total).append('\n')
                .append("通过。绘制次数包含前进、回退、过渡中断及稳定帧，快照为抽样检查。焦点检查在稳定帧执行。\n")
                .toString();
    }

    public static void main(String[] args) throws Exception {
        Path file = Path.of(args.length == 0 ? "build/reports/renderer-audit.txt" : args[0]).toAbsolutePath();
        Files.createDirectories(file.getParent());
        var task = new FutureTask<>(RendererAudit::audit);
        lastSnapshot = System.nanoTime();
        Platform.startup(task);
        try {
            String report = awaitReport(task);
            Files.writeString(file, report, StandardCharsets.UTF_8);
            // Windows can select a legacy console charset for the JavaExec child process.
            System.out.write(report.getBytes(StandardCharsets.UTF_8));
            System.out.flush();
        } catch (Exception failure) {
            Throwable problem = failure instanceof ExecutionException ? failure.getCause() : failure;
            var detail = new StringWriter();
            problem.printStackTrace(new PrintWriter(detail));
            Files.writeString(file, "画布回归失败\n" + detail, StandardCharsets.UTF_8);
            throw failure;
        } finally {
            Platform.exit();
        }
    }
}
