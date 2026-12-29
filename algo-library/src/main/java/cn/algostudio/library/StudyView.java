package cn.algostudio.library;

import cn.algostudio.engine.TraceBuilder;
import cn.algostudio.core.Board.*;
import java.lang.reflect.Array;
import java.util.*;
import java.util.function.Function;
import java.util.function.ToIntFunction;

/**
 * Holds no program logic. A probe explicitly passes live, in-scope locals, arrays and edges.
 * TraceBuilder freezes the values before the algorithm can mutate them again.
 */
final class StudyView {
    private final TraceBuilder trace;
    private final Set<String> previous = new LinkedHashSet<>();
    private final Set<String> current = new LinkedHashSet<>();
    private final List<String> registers = new ArrayList<>();
    private final Set<Integer> changes = new LinkedHashSet<>();
    private final Map<String,String> last = new LinkedHashMap<>();
    private final Map<String,String> values = new LinkedHashMap<>();
    private final IdentityHashMap<Object,Integer> numbers = new IdentityHashMap<>();
    private final List<Object> seen = new ArrayList<>();
    private final Map<String,Integer> pointers = new LinkedHashMap<>();
    private String written;
    private boolean structure;
    StudyView(TraceBuilder trace) { this.trace = trace; }

    // Deep optional searches keep a balanced trace even if their frontier grows unexpectedly.
    // A normal run records every event. The algorithm itself always executes to completion.
    private static final int DETAIL_LIMIT=16_000;
    private int hiddenDepth, detailedSteps;
    private boolean compacted;
    boolean branchEvent() {
        if (Thread.currentThread().isInterrupted()) throw new java.util.concurrent.CancellationException("已取消计算");
        if (hiddenDepth==0 && ++detailedSteps<=DETAIL_LIMIT) return true;
        compacted=true;
        return false;
    }
    boolean branchStart() {
        if (branchEvent()) return true;
        hiddenDepth++;
        return false;
    }
    boolean branchEnd() {
        if (hiddenDepth==0) return true;
        hiddenDepth--;
        return false;
    }
    String branchNote() {
        return compacted ? " 搜索超过 "+DETAIL_LIMIT+" 个细节步骤，重复分支已折叠，结果按完整计算展示。" : "";
    }
    // A four-wheel lock has 10,000 states. Retain the first expansion of every BFS
    // level, all small levels and the final hit. Never drop a level transition or move.
    private int level = -1, levelSteps;
    private boolean skipped;
    boolean levelDetail(int depth) {
        if (Thread.currentThread().isInterrupted()) throw new java.util.concurrent.CancellationException("已取消计算");
        if (level!=depth) {
            level=depth;
            levelSteps=0;
        }
        if (++levelSteps<=160) return true;
        skipped=true;
        return false;
    }
    String levelNote() {
        if (!skipped) return "";
        skipped=false;
        return " 已折叠同层其余重复扩展，搜索深度与结果来自完整运行。";
    }
    private Object frontier(String name, Object value) {
        // Append-only output of printNumbers. Keep both the start and the live end in view.
        if (name.equals("sequenceOut") && value instanceof List<?> out && out.size()>48) {
            var page=new ArrayList<Object>(25);
            page.addAll(out.subList(0,8));
            page.add("… 另 "+(out.size()-24)+" 项");
            page.addAll(out.subList(out.size()-16,out.size()));
            return page;
        }
        Collection<?> source=value instanceof Map<?,?> map ? map.entrySet()
                :value instanceof Set<?> || value instanceof Queue<?>
                || (value instanceof List<?> && (name.equals("front") || name.equals("back") || name.equals("upcoming"))) ? (Collection<?>)value : null;
        if (source==null || source.size()<=64) return value;
        // Indexed arrays are never shortened, and prefix positions in the queue stay exact.
        List<String> snapshot=new ArrayList<>();
        for(Object item:source) {
            if(snapshot.size()==24) break;
            snapshot.add(item instanceof Map.Entry<?,?> e
                ? TraceBuilder.print(e.getKey())+" → "+TraceBuilder.print(e.getValue()) : TraceBuilder.print(item));
        }
        snapshot.add("… 另 "+(source.size()-24)+" 项");
        return snapshot;
    }
    StudyView begin(String name) {
        written = name;
        trace.vars();
        registers.clear();
        changes.clear();
        values.clear();
        pointers.clear();
        current.clear();
        structure = false;
        return this;
    }
    StudyView scalar(String name,Object value) {
        trace.var(name,value);
        String text = TraceBuilder.print(value);
        values.put(name,text);
        if (!Objects.equals(last.get(name),text) || written.equals(name)) changes.add(registers.size());
        registers.add(name + " = " + text);
        return this;
    }
    StudyView lane(String name,Kind kind,Object value,Object... cursors) {
        value=frontier(name,value);
        trace.var(name,value);
        if (value == null) return this;
        structure = true;
        if (name.equals("towers") && value instanceof List<?> posts && posts.size()==3) {
            String[] names={"A 起始柱","B 辅助柱","C 目标柱"};
            for(int i=0; i<names.length; i++) {
                List<?> disks=(List<?>)posts.get(i);
                current.add(names[i]);
                trace.row(names[i],Kind.STACK,disks);
                if (!disks.isEmpty()) trace.focus(disks.size()-1);
            }
            return this;
        }
        current.add(name);
        if (value instanceof StringBuilder s) value = s.toString();
        if (value instanceof Map<?,?> map) {
            // Preserve insertion order. Snapshot nested arrays and mutable entries by value.
            value = map.entrySet().stream().map(e -> TraceBuilder.print(e.getKey()) + " → " + TraceBuilder.print(e.getValue())).toList();
        }
        trace.row(name,kind,value);
        int size = value.getClass().isArray() ? Array.getLength(value) :
                value instanceof CharSequence s ? s.length() :
                value instanceof Collection<?> coll ? coll.size() : 0;
        List<Object> names = new ArrayList<>();
        var indices = new LinkedHashSet<Integer>();
        for (int k = 0; k + 1 < cursors.length; k += 2) {
            int index = ((Number)cursors[k+1]).intValue();
            if (index < 0 || index > size) continue;
            names.add(cursors[k]);
            names.add(index);
            if (index < size) indices.add(index);
        }
        if (!names.isEmpty()) trace.ptr(names.toArray());
        if (indices.isEmpty() && size > 0 && name.equals(written)) {
            if (kind == Kind.QUEUE || kind == Kind.HEAP) indices.add(0);
            else if (kind == Kind.RESULT || kind == Kind.STACK || kind == Kind.HASH ||
                    kind == Kind.PATH || kind == Kind.STRING) indices.add(size-1);
        }
        if (kind == Kind.DP && indices.size() > 1 && written.equals(name)) {
            trace.focus(indices.getFirst()).deps(indices.stream().skip(1).mapToInt(i->i).toArray());
        } else trace.focus(indices.stream().mapToInt(i->i).toArray());
        return this;
    }
    StudyView skiplist(int[][] links, int[] keys, int level, int pos) {
        trace.var("links",links);
        // Anchor columns in the bottom list. Equal keys have distinct node ids.
        Map<Integer,Integer> column=new LinkedHashMap<>();
        for(int id=links[0][0]; id!=0 && column.size()<keys.length && !column.containsKey(id); id=links[0][id])
            column.put(id,column.size()+1);
        String[][] layers=new String[links.length][column.size()+2];
        for(int k=0;k<links.length;k++){
            var row=layers[links.length-1-k];
            Arrays.fill(row,"");
            row[0]="L"+(k+1);
            row[row.length-1]="∅";
            int remaining=keys.length;
            for(int id=links[k][0];id!=0 && remaining-->0;id=links[k][id]){
                Integer cell=column.get(id);
                if(cell!=null) row[cell]=Integer.toString(keys[id]);
            }
        }
        String name="跳表 · 底层有序";
        trace.grid(name,layers,level<0?-1:links.length-1-level,level<0?-1:column.getOrDefault(pos,0));
        current.add(name);
        structure=true;
        return this;
    }
    StudyView queens(List<?> path,int n) {
        char[][] board = new char[n][n];
        int row=-1,col=-1;
        for (int r=0; r<n; ++r) {
            Arrays.fill(board[r], '.');
            if (r>=path.size()) continue;
            Object choice=path.get(r);
            int c=choice instanceof Integer num ? num : choice.toString().indexOf('Q');
            if (c>=0 && c<n) {
                board[r][c]='Q';
                row=r;
                col=c;
            }
        }
        return grid("棋盘",board,row,col);
    }
    StudyView grid(String name,Object grid,int... cells) {
        if (grid == null) return this;
        int h = Array.getLength(grid), w = h == 0 || Array.get(grid,0)==null ? 0 : Array.getLength(Array.get(grid,0));
        boolean ragged = false;
        for (int i=0; i<h; i++) {
            Object rowData = Array.get(grid,i);
            if (rowData==null) return lane(name,Kind.ARRAY,grid);
            int width = Array.getLength(rowData);
            ragged |= width!=w;
            w = Math.max(w,width);
        }
        trace.var(name,grid);
        if (ragged) {
            String[][] cellsForDisplay = new String[h][w];
            for (int i=0; i<h; ++i) {
                Object rowData=Array.get(grid,i);
                for (int j=0; j<w; ++j) cellsForDisplay[i][j]=j<Array.getLength(rowData)
                        ? TraceBuilder.print(Array.get(rowData,j)) : "";
            }
            grid=cellsForDisplay;
        }
        structure = true;
        current.add(name);
        int row = -1, col = -1;
        var deps = new LinkedHashSet<Integer>();
        for (int i=0; i+1<cells.length; i+=2) {
            int r=cells[i], c=cells[i+1];
            if (r<0 || c<0 || r>=h || c>=w) continue;
            if (row<0) { row=r; col=c; }
            else if (row!=r || col!=c) deps.add(r*w+c);
        }
        trace.grid(name,grid,row,col,deps.stream().mapToInt(i->i).toArray());
        return this;
    }
    StudyView bipartite(int[][] graph, int active, int[] color) {
        var nodes = new ArrayList<Vertex>();
        var edges = new ArrayList<Edge>();
        for (int i=0; i<graph.length; i++) {
            int side=color==null ? 0 : color[i];
            Mark mark=active==i ? Mark.ACTIVE : side==1 ? Mark.PATH : side==2 ? Mark.DONE : Mark.NORMAL;
            String label=i+(side==1 ? " A" : side==2 ? " B" : "");
            nodes.add(new Vertex(i,label,mark));
            for (int v:graph[i]) {
                if (i>v) continue;
                boolean clash=side!=0 && color[v]==side;
                edges.add(new Edge(i,v,clash ? "同组" : "",false,
                        clash || active==i || active==v ? Mark.FOCUS : Mark.NORMAL));
            }
        }
        trace.network(new Network("无向图",Shape.GRAPH,nodes,edges,Map.of()));
        current.add("无向图");
        structure=true;
        return this;
    }
    StudyView graph(List<List<Integer>> adj, int active, int[] color) {
        var edges = new ArrayList<int[]>();
        for (int i=0; i<adj.size(); i++) for (int v:adj.get(i)) edges.add(new int[]{i,v});
        return graph(adj.size(), edges.toArray(int[][]::new),active,color);
    }
    StudyView graph(int n, int[][] pairs, int active, int[] color) {
        var nodes = new ArrayList<Vertex>();
        var edges = new ArrayList<Edge>();
        for (int i=0; i<n; i++) {
            Mark mark = active==i ? Mark.ACTIVE : color==null ? Mark.NORMAL
                    : color[i]==1 ? Mark.PATH : color[i]==2 ? Mark.DONE : Mark.NORMAL;
            nodes.add(new Vertex(i,Integer.toString(i),mark));
        }
        var counts = new LinkedHashMap<Long,Integer>();
        for (int[] pair:pairs) {
            long key = ((long)pair[0] << 32) | (pair[1] & 0xffffffffL);
            counts.merge(key,1,Integer::sum);
        }
        counts.forEach((key,count) -> {
            int from=(int)(key>>>32), to=key.intValue();
            edges.add(new Edge(from,to,count==1 ? "" : "×"+count,true,
                    active==from ? Mark.FOCUS : Mark.NORMAL));
        });
        trace.network(new Network("依赖关系",Shape.GRAPH,nodes,edges,Map.of()));
        current.add("依赖关系");
        structure = true;
        return this;
    }
    private int id(Object node) {
        if (!numbers.containsKey(node)) {
            numbers.put(node,seen.size());
            seen.add(node);
        }
        return numbers.get(node);
    }
    StudyView node(String name,Object node) {
        scalar(name,node==null ? "∅" : "#"+id(node)+" · "+node);
        if (node!=null) pointers.put(name,id(node));
        return this;
    }
    <N> StudyView linkedLevels(ToIntFunction<N> value, Function<N,N> left, Function<N,N> right,
                              Function<N,N> next) {
        var nodes=new ArrayList<Vertex>();
        var edges=new ArrayList<Edge>();
        for (int i=0; i<seen.size(); ++i) {
            @SuppressWarnings("unchecked") N n=(N)seen.get(i);
            boolean active=pointers.containsValue(i);
            nodes.add(new Vertex(i,Integer.toString(value.applyAsInt(n)),active?Mark.ACTIVE:Mark.NORMAL));
            N a=left.apply(n), b=right.apply(n), c=next.apply(n);
            if (a!=null) edges.add(new Edge(i,id(a),"L",true,Mark.NORMAL));
            if (b!=null) edges.add(new Edge(i,id(b),"R",true,Mark.NORMAL));
            if (c!=null) edges.add(new Edge(i,id(c),"next",true,Mark.FOCUS));
        }
        if (!nodes.isEmpty()) {
            String title="同层连接";
            trace.network(new Network(title,Shape.TREE,nodes,edges,pointers));
            current.add(title);
            structure=true;
        }
        return this;
    }
    private int originalVertices=-1;
    <N> StudyView adjacent(boolean tree, ToIntFunction<N> value, Function<N,List<N>> neighbors) {
        var nodes=new ArrayList<Vertex>();
        var edges=new ArrayList<Edge>();
        String title=tree?"多叉树":"原图与副本";
        for (int i=0; i<seen.size(); ++i) {
            @SuppressWarnings("unchecked") N n=(N)seen.get(i);
            boolean active=pointers.containsValue(i);
            boolean copied=!tree && originalVertices>=0 && i>=originalVertices;
            String label=(tree?"":copied?"副":"原")+value.applyAsInt(n);
            nodes.add(new Vertex(i,label,active?Mark.ACTIVE:copied?Mark.DONE:Mark.NORMAL));
            for (N dest:neighbors.apply(n)) {
                int target=id(dest);
                boolean both=!tree && neighbors.apply(dest).contains(n);
                if (!both || i<target) edges.add(new Edge(i,target,"",!both,
                        active || pointers.containsValue(target)?Mark.FOCUS:Mark.NORMAL));
            }
        }
        if (originalVertices<0) originalVertices=nodes.size();
        if (!nodes.isEmpty()) {
            trace.network(new Network(title,tree?Shape.TREE:Shape.GRAPH,nodes,edges,pointers));
            current.add(title);
            structure=true;
        }
        return this;
    }
    <N> StudyView circular(Shape initial, ToIntFunction<N> value, Function<N,N> left, Function<N,N> right) {
        // Switch layouts only after the last reciprocal link closes the entire ring.
        if (!seen.isEmpty()) {
            var ring = new ArrayList<Vertex>();
            var edges = new ArrayList<Edge>();
            @SuppressWarnings("unchecked") N head = (N)seen.getFirst();
            for (Object candidate : seen) {
                @SuppressWarnings("unchecked") N item = (N)candidate;
                if (value.applyAsInt(item)<value.applyAsInt(head)) head=item;
            }
            N node=head;
            for (int i=0;i<seen.size();i++) {
                N prev=left.apply(node), next=right.apply(node);
                if (prev==null || next==null || right.apply(prev)!=node || left.apply(next)!=node) break;
                int key=id(node);
                boolean active=pointers.containsValue(key);
                ring.add(new Vertex(key,Integer.toString(value.applyAsInt(node)),active?Mark.ACTIVE:Mark.NORMAL));
                edges.add(new Edge(key,id(prev),"prev",true,active?Mark.FOCUS:Mark.NORMAL));
                edges.add(new Edge(key,id(next),"next",true,active?Mark.FOCUS:Mark.NORMAL));
                node=next;
                if (node==head) {
                    if (ring.size()!=seen.size()) break;
                    trace.network(new Network("循环双向链表",Shape.LIST,ring,edges,pointers));
                    current.add("循环双向链表");
                    structure = true;
                    return this;
                }
            }
        }
        return links(initial,value,left,right);
    }
    <N> StudyView links(Shape shape,ToIntFunction<N> value,Function<N,N> first,Function<N,N> second) {
        return links(shape,null,value,first,second);
    }
    <N> StudyView links(Shape shape, Class<N> type, ToIntFunction<N> value,Function<N,N> first,Function<N,N> second) {
        var nodes = new ArrayList<Vertex>();
        var edges = new ArrayList<Edge>();
        for (int i=0; i<seen.size(); i++) {
            if (type!=null && !type.isInstance(seen.get(i))) continue;
            @SuppressWarnings("unchecked") N node = (N) seen.get(i);
            boolean active = pointers.containsValue(i);
            nodes.add(new Vertex(i,Integer.toString(value.applyAsInt(node)),active?Mark.ACTIVE:Mark.NORMAL));
            N a=first.apply(node);
            N b=second==null ? null : second.apply(node);
            if (a!=null) edges.add(new Edge(i,id(a),shape==Shape.TREE?"L":"next",true,active?Mark.FOCUS:Mark.NORMAL));
            if (b!=null) edges.add(new Edge(i,id(b),shape==Shape.TREE?"R":"random",true,active?Mark.FOCUS:Mark.NORMAL));
        }
        String name = shape==Shape.TREE ? "二叉树" : "链表";
        if (!nodes.isEmpty()) {
            var markers = new LinkedHashMap<String,Integer>();
            pointers.forEach((k,v)-> { if (type==null || type.isInstance(seen.get(v))) markers.put(k,v); });
            trace.network(new Network(name,shape,nodes,edges,markers));
            structure = true;
            current.add(name);
        }
        return this;
    }
    TraceBuilder show() {
        if (!registers.isEmpty() && (!structure || registers.size()<=8)) {
            current.add("当前状态");
            trace.row("当前状态",Kind.ARRAY,registers).focus(changes.stream().mapToInt(i->i).toArray());
        }
        for (String key:previous) if (!current.contains(key)) trace.remove(key);
        previous.clear();
        previous.addAll(current);
        last.clear();
        last.putAll(values);
        return trace;
    }
}