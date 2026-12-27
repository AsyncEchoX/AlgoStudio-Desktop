package cn.algostudio.debugger;

import cn.algostudio.core.Board;
import cn.algostudio.renderer.VisualBoard;
import javafx.css.PseudoClass;
import javafx.geometry.Orientation;
import javafx.geometry.Pos;
import javafx.scene.control.*;
import javafx.scene.layout.*;
import javafx.util.Duration;

import java.util.*;
import java.util.function.IntConsumer;
import java.util.stream.Collectors;

import static cn.algostudio.debugger.DebugSnapshot.*;

/** A frozen frame, expandable value tree, and the same canvas used by lessons. */
final class InspectorPane extends BorderPane {
    private static final PseudoClass CHANGED = PseudoClass.getPseudoClass("changed");
    private static final PseudoClass RELATED = PseudoClass.getPseudoClass("related");
    private static final Set<String> INTEGERS = Set.of("int", "short", "long", "byte", "Integer", "Long", "Short", "Byte",
            "int32_t", "int64_t", "long long", "long long int", "unsigned int", "unsigned long", "long unsigned int",
            "long long unsigned int", "size_t", "std::size_t", "unsigned short", "short int", "long int", "uint32_t", "uint64_t");
    private record Item(String name, Variable value, Variable old, boolean changed) {}
    private final VisualBoard board = new VisualBoard();
    private final Label hint = new Label("调试暂停后可查看变量、数组和对象引用");
    private final TreeView<Item> values = new TreeView<>();
    private final ListView<Frame> frames = new ListView<>();
    private final MenuButton pointer = new MenuButton("标注下标");
    private final Map<String, Set<String>> marked = new HashMap<>();
    private final Label scope = new Label();
    private final Label current = new Label("运行时状态");
    private final Tab variables = tab("变量与引用", values);
    private final Tab stack = tab("调用栈", frames);
    private final Set<String> open = new HashSet<>();
    private final IntConsumer location;
    private Runnable onInspect = () -> {};
    private DebugSnapshot snapshot, previous;
    private SnapshotBoard model;
    private SnapshotBoard.Relation relation;
    private Frame frame;
    private boolean assigning;

    InspectorPane(IntConsumer onLocation) {
        location = onLocation;
        setMinSize(180, 130);
        getStyleClass().add("jdi-inspector");
        board.setOnSelection(this::picked);
        var all = new Button("全部");
        all.setMinWidth(USE_PREF_SIZE);
        all.setOnAction(e -> {
            relation = null;
            values.getSelectionModel().clearSelection();
            values.refresh();
            board.resetView();
            refresh();
        });
        all.setTooltip(new Tooltip("重新显示当前栈帧中的全部结构"));
        var reset = new Button("复位");
        reset.setMinWidth(USE_PREF_SIZE);
        reset.setOnAction(e -> board.resetView());
        pointer.getStyleClass().add("jdi-indices");
        pointer.setPrefWidth(100);
        pointer.setMinWidth(96);
        pointer.setTooltip(new Tooltip("可勾选多个整数变量，同时标注在数组上。只标记可见范围内的下标。"));
        pointer.setOnShowing(e -> onInspect.run());
        current.setMinWidth(10);
        current.setMaxWidth(Double.MAX_VALUE);
        HBox.setHgrow(current, Priority.ALWAYS);
        var controls = new HBox(5, current, pointer, all, reset);
        controls.setAlignment(Pos.CENTER_LEFT);
        controls.getStyleClass().add("jdi-frame-tools");
        scope.setMinWidth(0);
        scope.setMaxWidth(Double.MAX_VALUE);
        scope.getStyleClass().add("jdi-scope");
        scope.managedProperty().bind(scope.visibleProperty());
        setTop(new VBox(controls, scope));
        values.setShowRoot(false);
        values.setCellFactory(view -> new TreeCell<>() {
            private final Label property = new Label();
            private final Label value = new Label();
            private final Label type = new Label();
            private final HBox box = new HBox(8, property, value, type);
            {
                box.setAlignment(Pos.CENTER_LEFT);
                property.getStyleClass().add("jdi-key");
                value.getStyleClass().add("jdi-value");
                type.getStyleClass().add("jdi-type");
                property.setMinWidth(43);
                value.setMaxWidth(300);
                type.setMaxWidth(140);
            }
            @Override protected void updateItem(Item item, boolean empty) {
                super.updateItem(item, empty);
                pseudoClassStateChanged(CHANGED, item != null && item.changed());
                pseudoClassStateChanged(RELATED, item != null && relation != null && relation.includes(item.value().id()));
                if (empty || item == null) { setGraphic(null); setText(null); setTooltip(null); return; }
                property.setText(item.name());
                String label = item.value().label();
                String note = item.changed() ? "\n新增变量" : "";
                if (item.changed() && item.old() != null) {
                    note = item.old().equals(item.value()) ? "\n所指对象的内容已变化" : "\n上次  " + item.old().label();
                    if (!item.old().reference() && !item.value().reference() && item.old().text().length() <= 12)
                        label = item.old().text() + " → " + label;
                }
                value.setText(label);
                type.setText(item.value().type());
                setGraphic(box);
                var tooltip = new Tooltip(item.name() + "  " + item.value().type() + "\n" + item.value().label() + note);
                tooltip.setShowDelay(Duration.millis(250));
                tooltip.setMaxWidth(500); tooltip.setWrapText(true);
                setTooltip(tooltip);
            }
        });
        values.getSelectionModel().selectedItemProperty().addListener((obs, old, item) -> {
            if (assigning) return;
            onInspect.run();
            relation = null;
            values.refresh();
            refresh();
        });
        frames.getSelectionModel().selectedItemProperty().addListener((obs, old, next) -> {
            if (!assigning && next != null) {
                onInspect.run();
                showFrame(next, false);
            }
        });
        frames.setPlaceholder(new Label("当前没有调用栈快照"));
        hint.setWrapText(true);
        hint.setMouseTransparent(true);
        hint.getStyleClass().add("jdi-hint");
        var graphic = new StackPane(board, hint);
        graphic.setMinSize(0, 50);
        TabPane tabs = new TabPane(variables, stack);
        tabs.setMinSize(0, 88);
        var split = new SplitPane(graphic, tabs);
        split.setOrientation(Orientation.VERTICAL);
        split.setDividerPositions(.5);
        setCenter(split);
        reset();
    }

    private static Tab tab(String name, Control content) {
        Tab tab = new Tab(name, content);
        tab.setClosable(false);
        return tab;
    }

    void setLight(boolean value) { board.setLight(value); }
    void setReduced(boolean value) { board.setReduced(value); }
    void setFrameInterval(double millis) { board.setDurationMillis(Math.min(330, millis * .72)); }
    void onInspect(Runnable inspect) { onInspect = Objects.requireNonNull(inspect); }
    void reset() {
        assigning = true;
        snapshot = previous = null; frame = null;
        model = null; relation = null; marked.clear();
        scope.setVisible(false);
        current.setText("运行时状态");
        variables.setText("变量与引用");
        stack.setText("调用栈");
        pointer.hide(); pointer.getItems().clear(); pointer.setDisable(true); pointer.setText("标注下标");
        frames.getItems().clear(); values.setRoot(null);
        open.clear();
        board.show(Board.EMPTY, false);
        board.setVisible(false);
        board.resetView();
        hint.setText("调试暂停后可查看数组、引用和调用栈");
        hint.setVisible(true);
        assigning = false;
    }

    void show(DebugSnapshot state, DebugSnapshot before, boolean animate) {
        snapshot = state;
        previous = before;
        assigning = true;
        frames.getItems().setAll(snapshot.frames());
        frames.getSelectionModel().selectFirst();
        stack.setText("调用栈  " + state.frames().size());
        assigning = false;
        if (!state.frames().isEmpty()) showFrame(state.frames().getFirst(), animate);
    }

    private void showFrame(Frame selected, boolean animate) {
        assigning = true;
        try {
            boolean sameMethod = frame != null && frame.method().equals(selected.method());
            relation = null;
            frame = selected;
            current.setText(frame.toString());
            current.setTooltip(new Tooltip("线程  " + snapshot.thread() + "\n" + frame));
            location.accept(frame.line());
            rebuildPointers();
            variables.setText("变量与引用  " + frame.variables().size());
            var chosen = values.getSelectionModel().getSelectedItem();
            String selectedName = !sameMethod || chosen == null || chosen.getValue() == null ? null : chosen.getValue().name();
            var root = new TreeItem<Item>();
            Frame past = snapshot.priorFrame(frame, previous);
            frame.variables().forEach((name, v) -> root.getChildren().add(node(name, v,
                    past == null ? null : past.variables().get(name), Set.of(), frame.method() + "." + name, 0)));
            root.setExpanded(true);
            values.getSelectionModel().clearSelection();
            values.setRoot(root);
            for (var child : root.getChildren()) {
                if (child.getValue().name().equals(selectedName)) values.getSelectionModel().select(child);
            }
        } finally { assigning = false; }
        refresh(animate);
    }

    private TreeItem<Item> node(String name, Variable value, Variable old, Set<Long> path, String key, int depth) {
        var object = snapshot.objects().get(value.id());
        var past = previous == null ? null : previous.objects().get(value.id());
        boolean changed = previous != null && (!value.equals(old) || object != null && !object.equals(past));
        var item = new TreeItem<>(new Item(name, value, old, changed));
        if (object == null || path.contains(value.id()) || depth >= 16) return item;
        var seen = new HashSet<>(path);
        seen.add(value.id());
        if (object.fields().isEmpty() && object.items().isEmpty() && object.entries().isEmpty()) return item;
        // Populate only expanded branches. A graph can contain exponentially many paths to the same object.
        item.getChildren().add(new TreeItem<>());
        item.expandedProperty().addListener((obs, wasExpanded, expanded) -> {
            if (!expanded) { open.remove(key); return; }
            open.add(key);
            if (item.getChildren().isEmpty() || item.getChildren().getFirst().getValue() != null) return;
            List<TreeItem<Item>> children = new ArrayList<>();
            object.fields().forEach((field, v) -> children.add(node(field, v, past == null ? null : past.fields().get(field),
                    seen, key + "." + field, depth + 1)));
            for (int i = 0; i < object.items().size(); i++)
                children.add(node("[" + i + "]", object.items().get(i), past == null || i >= past.items().size() ? null :
                        past.items().get(i), seen, key + "[" + i + "]", depth + 1));
            int i = 0;
            for (var entry : object.entries()) {
                Entry was = past == null || i >= past.entries().size() ? null : past.entries().get(i);
                if (entry.value() == null) children.add(node("[" + i + "]", entry.key(), was == null ? null : was.key(),
                        seen, key + "[" + i + "]", depth + 1));
                else {
                    children.add(node("键 " + i, entry.key(), was == null ? null : was.key(), seen, key + ".key" + i, depth + 1));
                    children.add(node("值 " + i, entry.value(), was == null ? null : was.value(), seen, key + ".value" + i, depth + 1));
                }
                i++;
            }
            item.getChildren().setAll(children);
        });
        if (open.contains(key)) item.setExpanded(true);
        return item;
    }

    private Set<String> indices() {
        return marked.computeIfAbsent(frame.method(), name -> new LinkedHashSet<>());
    }

    private void rebuildPointers() {
        var names = frame.variables().entrySet().stream().filter(e -> INTEGERS.contains(e.getValue().type()))
                .map(Map.Entry::getKey).toList();
        var selected = indices();
        pointer.getItems().clear();
        pointer.setDisable(names.isEmpty());
        for (String name : names) {
            var box = new CheckBox(name + "  =  " + frame.variables().get(name).text());
            box.setUserData(name);
            box.setSelected(selected.contains(name));
            box.setOnAction(e -> {
                if (box.isSelected()) selected.add(name); else selected.remove(name);
                updatePointerTitle(names);
                refresh(true);
            });
            pointer.getItems().add(new CustomMenuItem(box, false));
        }
        if (!names.isEmpty()) {
            var clear = new MenuItem("取消所有下标");
            clear.setOnAction(e -> { selected.clear(); rebuildPointers(); refresh(true); });
            pointer.getItems().addAll(new SeparatorMenuItem(), clear);
        }
        updatePointerTitle(names);
    }
    private void updatePointerTitle(List<String> names) {
        long n = names.stream().filter(indices()::contains).count();
        pointer.setText(n == 0 ? "标注下标" : "下标 · " + n);
    }

    private void picked(VisualBoard.Selection hit) {
        if (model == null) return;
        var picked = model.relation(hit);
        if (picked == null) return;
        onInspect.run();
        relation = picked.equals(relation) ? null : picked;
        values.refresh();
        refresh();
    }

    private void updateScope(Item focus) {
        String path = snapshot.frames().reversed().stream().map(f -> {
            String method = f.method();
            return method.substring(method.lastIndexOf('.') + 1);
        }).collect(Collectors.joining("  ›  "));
        long statics = frame.variables().keySet().stream().filter(k -> k.contains(".") || k.startsWith("::")).count();
        String detail = path + "   ·   局部 " + (frame.variables().size() - statics) + (statics == 0 ? "" : "   ·   静态 " + statics);
        if (relation != null) {
            detail = relation.target() == 0 ? "#" + relation.source() + "  " + snapshot.objects().get(relation.source()).type()
                    : "#" + relation.source() + "." + relation.field() + " → #" + relation.target();
            String aliases = frame.variables().entrySet().stream().filter(e -> relation.includes(e.getValue().id()))
                    .map(e -> e.getKey() + " #" + e.getValue().id()).collect(Collectors.joining("、"));
            if (!aliases.isBlank()) detail += "   ·   " + aliases;
        } else if (focus != null) {
            detail = focus.name() + "  =  " + focus.value().label() + "   ·   " + frame.method();
        }
        scope.setText(detail);
        scope.setVisible(true);
        scope.pseudoClassStateChanged(RELATED, relation != null);
        var help = new Tooltip(detail + "\n当前作用域  " + frame + "\n" + String.join("、", frame.variables().keySet())
                + "\n金色标记相对上一帧新增或变化的变量。单击节点或引用线可查看关联。");
        help.setWrapText(true); help.setMaxWidth(490);
        scope.setTooltip(help);
    }

    private void refresh() { refresh(false); }
    private void refresh(boolean animate) {
        if (assigning || frame == null || snapshot == null) return;
        var chosen = values.getSelectionModel().getSelectedItem();
        Item focus = chosen == null ? null : chosen.getValue();
        updateScope(focus);
        model = new SnapshotBoard(snapshot, frame, indices(), previous, relation);
        Board picture = focus == null ? model.draw("", null) : model.draw(focus.name(), focus.value());
        board.show(picture, animate);
        board.setVisible(!Board.EMPTY.equals(picture));
        hint.setText("此栈帧还没有可见变量");
        hint.setVisible(Board.EMPTY.equals(picture));
    }
}
