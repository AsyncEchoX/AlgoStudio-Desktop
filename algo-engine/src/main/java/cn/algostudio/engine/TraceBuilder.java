package cn.algostudio.engine;

import cn.algostudio.core.*;
import cn.algostudio.core.Board.*;
import java.lang.reflect.Array;
import java.util.*;
import java.util.concurrent.CancellationException;
import java.util.function.IntFunction;

/** A recorder lives for exactly one computation. It never holds mutable algorithm data. */
public final class TraceBuilder {
    public static final int MAX_EVENTS=24_000, MAX_CELLS=8192, MAX_DEPTH=128;
    private static final int MAX_RETAINED=1_500_000;
    private final List<Frame> frames=new ArrayList<>();
    private final Map<String,Lane> lanes=new LinkedHashMap<>();
    private final Map<String,Grid> grids=new LinkedHashMap<>();
    private final Map<String,Network> networks=new LinkedHashMap<>();
    private final List<Call> calls=new ArrayList<>();
    private final List<Integer> ids=new ArrayList<>();
    private final LinkedHashMap<Integer,Vertex> treeNodes=new LinkedHashMap<>();
    private final Map<Integer,Edge> treeEdges=new LinkedHashMap<>();
    private final Map<String,String> vars=new LinkedHashMap<>();
    private String selected="", matrix="";
    private Quiz quiz;
    private Call returned;
    private static final StackWalker STACK_WALKER=StackWalker.getInstance();
    private String owner;
    private int firstBodyLine;
    private int[] solutionLines;

    /** javac line table of the woven solution to the source seen by the learner. */
    public TraceBuilder sourceMap(Class<?> solution,int start,int[] lines) {
        owner=solution.getName(); firstBodyLine=start; solutionLines=lines.clone();
        return this;
    }
    private int callerLine() {
        if (owner==null) return sourceLine;
        return STACK_WALKER.walk(frames->frames
            .filter(f->owner.equals(f.getClassName())||f.getClassName().startsWith(owner+"$")).skip(1)
            .mapToInt(f->f.getLineNumber()-firstBodyLine)
            .filter(i->i>=0 && i<solutionLines.length)
            .map(i->solutionLines[i]).filter(n->n>0).findFirst().orElse(sourceLine));
    }
    private int sourceLine=1, cmp,access,swaps,invocations,depth,states,seq,retained;
    private boolean drawCalls;
    private int returning=-1;
    private boolean finished;

    public TraceBuilder line(int line) { sourceLine=line; return this; }
    public TraceBuilder check(boolean ok,String error) {
        if (!ok) throw new IllegalArgumentException(error);
        return this;
    }
    private void budget(int delta) {
        if (Thread.currentThread().isInterrupted()) throw new CancellationException("已取消计算");
        retained+=delta;
        check(retained<=MAX_RETAINED,"状态变化过多，请减小输入规模后再试。");
    }
    private <E> List<E> vector(int size, IntFunction<E> values,List<E> old) {
        check(size<=MAX_CELLS,"单个结构超过 "+MAX_CELLS+" 个元素，请缩短输入。");
        Blocks<E> b=Blocks.from(size,values,old);
        budget(b.newEntries(old));
        return b;
    }
    public TraceBuilder row(String name,Object data) { return row(name,Kind.ARRAY,data); }
    public TraceBuilder row(String name,Kind kind,Object data) {
        selected=name;
        List<String> old=lanes.containsKey(name) ? lanes.get(name).values() : List.of();
        final List<String> contents;
        if(data instanceof CharSequence chars) {
            contents=vector(chars.length(),i->String.valueOf(chars.charAt(i)),old);
        } else if(data!=null && data.getClass().isArray()) {
            contents=vector(Array.getLength(data),i->print(Array.get(data,i)),old);
        } else {
            Collection<?> collection;
            if(data instanceof Map<?,?> m) collection=m.entrySet();
            else if(data instanceof Collection<?> c) collection=c;
            else collection=Collections.singletonList(data);
            Iterator<?> it=collection.iterator();
            contents=vector(collection.size(),i->print(it.next()),old);
        }
        lanes.put(name,new Lane(name,kind,contents));
        return this;
    }
    public TraceBuilder use(String name) {
        check(lanes.containsKey(name),"找不到数据行 "+name);
        selected=name;
        return this;
    }
    public TraceBuilder remove(String name) {
        grids.remove(name); lanes.remove(name); networks.remove(name);
        return this;
    }
    private static List<Integer> indices(int... a) { return Arrays.stream(a).boxed().toList(); }
    private static Map<String,Integer> pointers(Object... pairs) {
        if (pairs.length%2!=0) throw new IllegalArgumentException("指针名与位置必须成对出现");
        Map<String,Integer> m=new LinkedHashMap<>();
        for(int i=0;i<pairs.length;i+=2)
            if (pairs[i+1]!=null) m.put(String.valueOf(pairs[i]),((Number)pairs[i+1]).intValue());
        return m;
    }
    private TraceBuilder change(Map<String,Integer> p, Integer lo, Integer hi,List<Integer> active,
                                List<Integer> done,List<Integer> deps,Integer a,Integer b) {
        Lane l=Objects.requireNonNull(lanes.get(selected),"请先选择数据行");
        lanes.put(selected,new Lane(l.name(),l.kind(),l.values(),p==null?l.pointers():p,
            lo==null?l.lo():lo,hi==null?l.hi():hi,active==null?l.active():active,done==null?l.done():done,
            deps==null?l.deps():deps,a==null?l.a():a,b==null?l.b():b));
        return this;
    }
    public TraceBuilder ptr(Object... pairs) { return change(pointers(pairs),null,null,null,null,null,null,null); }
    public TraceBuilder range(int lo,int hi) { return change(null,lo,hi,null,null,null,null,null); }
    public TraceBuilder focus(int... indices) { return change(null,null,null,indices(indices),null,null,null,null); }
    public TraceBuilder done(int... indices) { return change(null,null,null,null,indices(indices),null,null,null); }
    public TraceBuilder deps(int... indices) { return change(null,null,null,null,null,indices(indices),null,null); }
    public TraceBuilder swap(int a,int b) { return change(null,null,null,List.of(a,b),null,null,a,b); }

    public TraceBuilder grid(String name,Object data,int row,int col,int... dependencies) {
        matrix=name;
        int h=Array.getLength(data),w=h==0 ? 0 : Array.getLength(Array.get(data,0));
        check((long)h*w<=MAX_CELLS,"表格过大，请减小行列数。");
        for (int i=0;i<h;i++) check(Array.getLength(Array.get(data,i))==w,"矩阵每行必须等长。");
        Grid old=grids.get(name);
        List<String> cells=vector(h*w,i->print(Array.get(Array.get(data,i/w),i%w)),old==null?List.of():old.values());
        grids.put(name,new Grid(name,h,w,cells,row<0||col<0?-1:row*w+col,indices(dependencies),List.of()));
        return this;
    }
    public TraceBuilder path(int... path) {
        Grid g=Objects.requireNonNull(grids.get(matrix),"请先选择表格");
        grids.put(matrix,new Grid(matrix,g.rows(),g.cols(),g.values(),g.current(),g.deps(),indices(path)));
        return this;
    }
    public TraceBuilder network(Network n) {
        Network before=networks.get(n.name());
        List<Vertex> v=vector(n.nodes().size(),n.nodes()::get,before==null?List.of():before.nodes());
        List<Edge> e=vector(n.edges().size(),n.edges()::get,before==null?List.of():before.edges());
        networks.put(n.name(),new Network(n.name(),n.shape(),v,e,n.pointers()));
        return this;
    }
    public TraceBuilder network(String name,Shape shape,List<Vertex> nodes,List<Edge> edges,Object... ptr) {
        return network(new Network(name,shape,nodes,edges,pointers(ptr)));
    }
    public TraceBuilder vars(Object... pairs) {
        check(pairs.length%2==0,"变量名与值必须成对出现");
        vars.clear();
        for(int i=0;i<pairs.length;i+=2) var(String.valueOf(pairs[i]),pairs[i+1]);
        return this;
    }
    public TraceBuilder var(String name,Object value) {
        vars.put(name,shorten(print(value),2048));
        return this;
    }
    public TraceBuilder quiz(String question,Object answer,String reason) {
        quiz=new Quiz(question,print(answer),reason);
        return this;
    }
    public TraceBuilder count(int comparisons,int accesses) { cmp+=comparisons; access+=accesses; return this; }
    public TraceBuilder tree() { drawCalls=true; return this; }
    public TraceBuilder enter(String name,String args) {
        check(calls.size()<MAX_DEPTH,"调用深度超过 "+MAX_DEPTH+" 层，请缩短输入。");
        int id=++seq;
        if(drawCalls) {
            if (!ids.isEmpty()) treeEdges.put(id,new Edge(ids.getLast(),id,"",true,Mark.NORMAL));
            treeNodes.put(id,new Vertex(id,args.isEmpty()?name:args,Mark.NORMAL));
            if(treeNodes.size()>180) {
                var it=treeNodes.keySet().iterator();
                while(it.hasNext()) {
                    int victim=it.next();
                    if (!ids.contains(victim) && victim!=id) {
                        it.remove();
                        treeEdges.remove(victim);
                        break;
                    }
                }
            }
        }
        ids.add(id);
        calls.add(new Call(name,args,Map.of(),callerLine(),""));
        depth=Math.max(depth,calls.size());
        return this;
    }
    public TraceBuilder leave(Object result) {
        check(!calls.isEmpty(),"调用栈为空，无法返回");
        Call leaving=calls.removeLast();
        returned=new Call(leaving.name(),leaving.args(),leaving.locals(),leaving.line(),shorten(print(result),2048));
        returning=ids.removeLast();
        if (drawCalls) {
            Vertex v=treeNodes.get(returning);
            treeNodes.put(returning,new Vertex(returning,v.label()+" → "+shorten(print(result),16),Mark.DONE));
        }
        vars.clear();
        if (!calls.isEmpty()) vars.putAll(calls.getLast().locals());
        vars.put("返回 · "+leaving.name(),shorten(print(result),128));
        return this;
    }
    private void recordTree() {
        var nodes=new ArrayList<Vertex>();
        var edges=new ArrayList<Edge>();
        var path=new HashSet<>(ids);
        for(Vertex v:treeNodes.values()) {
            boolean active=path.contains(v.id());
            nodes.add(active?new Vertex(v.id(),v.label(),ids.getLast()==v.id()?Mark.ACTIVE:Mark.PATH):v);
            Edge e=treeEdges.get(v.id());
            if(e!=null && treeNodes.containsKey(e.from()))
                edges.add(active?new Edge(e.from(),e.to(),"",true,Mark.PATH):e);
        }
        network(seq>180?"递归树 · 保留活动路径和近期调用":"递归树",Shape.RECURSION,nodes,edges);
        if(seq>180) networks.remove("递归树");
    }
    public TraceBuilder step(Op op,String text,Object... values) {
        check(!finished,"已经完成执行");
        check(frames.size()<MAX_EVENTS,"执行超过 "+MAX_EVENTS+" 步，请使用更小的输入。");
        budget(calls.size()+1);
        if(values.length>0) vars(values);
        switch(op) {
            case COMPARE -> cmp++;
            case READ, WRITE -> access++;
            case SWAP -> { swaps++; access+=4; }
            case ENTER_FUNCTION -> invocations++;
            case UPDATE_DP -> states++;
            default -> { }
        }
        if(!calls.isEmpty() && returning<0) {
            Call c=calls.getLast();
            calls.set(calls.size()-1,new Call(c.name(),c.args(),vars,c.line(),c.result()));
        }
        if(drawCalls && !treeNodes.isEmpty()) recordTree();
        int n=frames.size()+1;
        Board board=new Board(List.copyOf(lanes.values()),List.copyOf(networks.values()),List.copyOf(grids.values()));
        if(!frames.isEmpty() && board.equals(frames.getLast().board())) board=frames.getLast().board();
        frames.add(new Frame(n,sourceLine,op,text,board,vars,calls,returned,quiz,new Stats(cmp,swaps,access,invocations,depth,states,n)));
        quiz=null; returning=-1; returned=null;
        String last=selected;
        for(Lane l:board.lanes()) if(l.a()!=-1) {
            selected=l.name();
            change(null,null,null,null,null,null,-1,-1);
        }
        selected=last;
        return this;
    }
    public Trace finish(Object output,int fallbackLine) {
        check(calls.isEmpty(),"算法结束时仍有未返回的栈帧");
        String result=print(output);
        check(!frames.isEmpty(),"课程未记录事件");
        if(frames.getLast().op()!=Op.RETURN_FUNCTION) sourceLine=fallbackLine;
        var("结果",result);
        step(Op.OUTPUT,"执行结束，结果为 "+shorten(result.isEmpty()?"空字符串":result,420)+"。");
        finished=true;
        return new History(List.copyOf(frames),result);
    }
    /** Arrays inside heaps, queues or maps are values too. Never expose the VM identity of a coordinate. */
    public static String print(Object value) {
        if (value==null) return "null";
        if (value instanceof Collection<?> || value instanceof Map<?,?> ||
                value instanceof Map.Entry<?,?> || value instanceof Object[]) {
            StringBuilder text=new StringBuilder();
            appendValue(text,value,new IdentityHashMap<>());
            return text.toString();
        }
        if (!value.getClass().isArray()) return String.valueOf(value);
        String text=Arrays.deepToString(new Object[]{value});
        return text.substring(1,text.length()-1);
    }
    private static void appendValue(StringBuilder out,Object value,IdentityHashMap<Object,Boolean> path) {
        if (!(value instanceof Collection<?> || value instanceof Map<?,?> ||
                value instanceof Map.Entry<?,?> || value instanceof Object[])) {
            out.append(print(value));
            return;
        }
        if (path.put(value,true)!=null) {out.append("…");return;}
        if (value instanceof Map.Entry<?,?> e) {
            appendValue(out,e.getKey(),path);
            out.append('=');
            appendValue(out,e.getValue(),path);
        } else {
            boolean map=value instanceof Map<?,?>;
            Iterable<?> items=value instanceof Map<?,?> m ? m.entrySet() :
                    value instanceof Object[] a ? Arrays.asList(a) : (Collection<?>)value;
            out.append(map?'{':'[');
            boolean first=true;
            for(Object item:items) {
                if(!first)out.append(", ");
                appendValue(out,item,path);
                first=false;
            }
            out.append(map?'}':']');
        }
        path.remove(value);
    }
    private static String shorten(String s,int n) { return s.length()<=n?s:s.substring(0,n)+"…"; }
    private record History(List<Frame> frames,String result) implements Trace {
        public int size(){ return frames.size(); }
        public Frame at(int i){ return frames.get(i); }
    }
}
