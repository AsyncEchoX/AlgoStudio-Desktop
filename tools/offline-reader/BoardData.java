package cn.algostudio.library;

import cn.algostudio.core.Board;
import cn.algostudio.core.Frame;
import java.nio.*;
import java.util.*;
import java.security.*;

/**
 * Losslessly store the desktop Board in a form suitable for local random access.
 * String tables are per sample. All displayed positions remain zero-based. A patch
 * is a series of copied spans and literal integer sequences.
 * At an anchor the baseline is empty, so seeking needs at most 127 predecessors.
 */
final class BoardData {
    static final int STRIDE=128;
    private final Map<String,Integer> text=new LinkedHashMap<>();
    private final List<Object[]> steps=new ArrayList<>();
    private final MessageDigest check;
    private int[] prior=new int[0], buf=new int[512];
    private int length;
    private ByteBuffer bytes=ByteBuffer.allocate(4096).order(ByteOrder.LITTLE_ENDIAN);
    BoardData() {
        try { check=MessageDigest.getInstance("SHA-256"); }
        catch(NoSuchAlgorithmException e){ throw new AssertionError(e); }
    }
    private int intern(String value){
        return text.computeIfAbsent(Objects.requireNonNull(value),k->text.size());
    }
    private void put(int n){
        if(length==buf.length)buf=Arrays.copyOf(buf,length*2);
        buf[length++]=n;
    }
    private void values(List<String> data){
        put(data.size());
        for(String v:data)put(intern(v));
    }
    private void indices(List<Integer> data){
        put(data.size());
        for(int v:data)put(v);
    }
    private void pointers(Map<String,Integer> data){
        put(data.size());
        for(var v:data.entrySet()){put(intern(v.getKey()));put(v.getValue());}
    }
    private int[] encode(Board b){
        length=0;
        put(b.lanes().size());
        for(var row:b.lanes()) {
            put(intern(row.name())); put(row.kind().ordinal());
            values(row.values()); pointers(row.pointers());
            put(row.lo()); put(row.hi()); indices(row.active()); indices(row.done()); indices(row.deps());
            put(row.a()); put(row.b());
        }
        put(b.grids().size());
        for(var grid:b.grids()){
            put(intern(grid.name()));put(grid.rows());put(grid.cols());
            values(grid.values());put(grid.current());indices(grid.deps());indices(grid.path());
        }
        put(b.networks().size());
        for(var net:b.networks()){
            put(intern(net.name()));put(net.shape().ordinal());
            put(net.nodes().size());
            for(var node:net.nodes()){put(node.id());put(intern(node.label()));put(node.mark().ordinal());}
            put(net.edges().size());
            for(var e:net.edges()){
                put(e.from());put(e.to());put(intern(e.label()));put(e.directed()?1:0);put(e.mark().ordinal());
            }
            pointers(net.pointers());
        }
        return Arrays.copyOf(buf,length);
    }
    private int[] starts=new int[256], older=new int[1024];
    private int bucket(int[] a,int i) {
        int k=((a[i]*8191 + a[i+1])*1031+a[i+2])*131 + a[i+3];
        return (k^(k>>>16)) & (starts.length-1);
    }
    /** A positive length copies from the preceding frame at the saved offset.
     * A negative length is followed by literals. Whole subtrees can move intact
     * when the first row shrinks. Compare actual values even on bucket hits. */
    private int[] delta(int[] next){
        length=0;
        while(starts.length<prior.length*2)starts=new int[starts.length*2];
        if(older.length<prior.length)older=new int[starts.length];
        Arrays.fill(starts,-1);
        for(int at=prior.length-4;at>=0;at--){
            int key=bucket(prior,at);
            older[at]=starts[key];starts[key]=at;
        }
        int literal=0,i=0;
        while(i+3<next.length){
            int best=0,where=0,limit=0;
            for(int j=starts[bucket(next,i)]; j>=0 && limit++<10; j=older[j]){
                int n=0;
                while(j+n<prior.length && i+n<next.length && prior[j+n]==next[i+n])n++;
                if(n>best){best=n;where=j;}
                if(i+best==next.length)break;
            }
            if(best<4){i++;continue;}
            if(literal<i){put(literal-i);for(int k=literal;k<i;k++)put(next[k]);}
            put(best);put(where-i);
            literal=i+=best;
        }
        if(literal<next.length){
            put(literal-next.length);
            for(int k=literal;k<next.length;k++)put(next[k]);
        }
        return Arrays.copyOf(buf,length);
    }
    void add(Frame f){
        int[] data=encode(f.board());
        if(steps.size()%STRIDE==0)prior=new int[0];
        var q=f.quiz();
        Object[] step={delta(data),intern(f.explanation()),q==null?null:new int[]{
                intern(q.question()),intern(q.answer()),intern(q.reason())}};
        if(bytes.capacity()<4*(data.length+1))bytes=ByteBuffer.allocate(8*(data.length+1)).order(ByteOrder.LITTLE_ENDIAN);
        bytes.clear();
        bytes.putInt(data.length);
        for(int n:data)bytes.putInt(n);
        check.update(bytes.array(),0,bytes.position());
        prior=data;steps.add(step);
    }
    Object finish(){
        return new Object[]{text.keySet().toArray(String[]::new),steps,HexFormat.of().formatHex(check.digest())};
    }
}
