package cn.algostudio.renderer;

import cn.algostudio.core.Board;
import cn.algostudio.core.Board.*;
import java.util.*;
import java.util.stream.Collectors;

/** Plain text for the immutable logical frame, including offscreen and folded data. */
final class BoardText {
    private BoardText() {}

    static String render(Board board) {
        var parts = new StringJoiner("\n\n");
        board.lanes().forEach(row -> parts.add(lane(row)));
        board.grids().forEach(table -> parts.add(grid(table)));
        board.networks().forEach(net -> parts.add(network(net)));
        return parts.toString();
    }

    private static void pointers(StringBuilder text, Map<String,Integer> map, String prefix) {
        if (map.isEmpty()) return;
        var names = new StringJoiner("    ");
        map.forEach((name, index) -> names.add(Ink.readable(name) + " = " + prefix + index));
        text.append("\n指针  ").append(names);
    }

    private static String values(List<String> values) {
        return values.stream().map(Ink::readable).collect(Collectors.joining(", ", "[", "]"));
    }

    private static String lane(Lane row) {
        String kind = switch (row.kind()) {
            case ARRAY -> "数组";
            case STRING -> "字符串";
            case STACK -> "栈底 → 栈顶";
            case QUEUE, DEQUE -> "队首 → 队尾";
            case HASH -> "哈希表";
            case HEAP -> "堆数组";
            case DP -> "状态表";
            case PATH -> "路径";
            case RESULT -> "结果";
            case DISTANCE -> "距离";
        };
        var text = new StringBuilder(Ink.readable(row.name())).append(" · ").append(kind).append('\n');
        if (row.kind() == Kind.STRING) text.append(Ink.readable(String.join("", row.values())));
        else text.append(values(row.values()));
        pointers(text, row.pointers(), "");
        if (row.lo() >= 0) text.append("\n区间  [").append(row.lo()).append(", ").append(row.hi()).append(')');
        if (!row.active().isEmpty()) text.append("\n当前下标  ").append(row.active());
        if (!row.done().isEmpty()) text.append("\n已完成下标  ").append(row.done());
        if (!row.deps().isEmpty()) text.append("\n依赖下标  ").append(row.deps());
        if (row.a() >= 0 && row.b() >= 0) text.append("\n交换下标  ").append(row.a()).append(" ↔ ").append(row.b());
        return text.toString();
    }

    private static String grid(Grid g) {
        var text = new StringBuilder(Ink.readable(g.name())).append(" · ").append(g.rows()).append(" × ").append(g.cols());
        if (g.values().isEmpty()) return text.append("\n空表").toString();
        for (int i = 0; i < g.rows(); i++) {
            var cells = g.values().subList(i * g.cols(), (i + 1) * g.cols());
            text.append("\n[").append(i).append("]  ").append(values(cells));
        }
        if (g.current() >= 0) text.append("\n当前格  ").append(cell(g, g.current()));
        if (!g.deps().isEmpty()) text.append("\n依赖  ").append(g.deps().stream()
                .map(i -> cell(g, i)).collect(Collectors.joining("  ")));
        if (!g.path().isEmpty()) text.append("\n路径  ").append(g.path().stream()
                .map(i -> cell(g, i)).collect(Collectors.joining(" → ")));
        return text.toString();
    }

    private static String cell(Grid g, int i) {
        return "(" + i / g.cols() + ", " + i % g.cols() + ")";
    }

    private static String network(Network net) {
        String id = net.shape() == Shape.LIST ? "@" : "#";
        var text = new StringBuilder(Ink.readable(net.name())).append(" · ").append(net.nodes().size())
                .append(" 个节点，").append(net.edges().size()).append(" 条边");
        pointers(text, net.pointers(), id);
        for (var v : net.nodes())
            text.append('\n').append(id).append(v.id()).append("  ").append(Ink.readable(v.label())).append(mark(v.mark()));
        for (var edge : net.edges()) {
            text.append('\n').append(id).append(edge.from()).append(edge.directed() ? " → " : " — ").append(id).append(edge.to());
            if (!edge.label().isEmpty()) text.append("  ").append(Ink.readable(edge.label()));
            text.append(mark(edge.mark()));
        }
        return text.toString();
    }

    private static String mark(Mark mark) {
        return switch (mark) {
            case NORMAL -> "";
            case ACTIVE -> "  [当前]";
            case DONE -> "  [已完成]";
            case PATH -> "  [路径]";
            case FOCUS -> "  [焦点]";
            case MUTED -> "  [淡化]";
            case RED -> "  [红色]";
            case BLACK -> "  [黑色]";
        };
    }
}
