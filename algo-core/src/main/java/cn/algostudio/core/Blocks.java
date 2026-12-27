package cn.algostudio.core;

import java.util.*;
import java.util.function.IntFunction;

/** Persistent chunked vector. One write duplicates a directory and at most one small chunk. */
public final class Blocks<E> extends AbstractList<E> implements RandomAccess {
    private static final int BITS = 4;
    private static final int WIDTH = 1 << BITS;
    private final int size;
    private final Object[][] chunks;

    private Blocks(int size, Object[][] chunks) {
        this.size = size;
        this.chunks = chunks;
    }

    public static <E> List<E> freeze(List<E> source) {
        return source instanceof Blocks<?> ? source : List.copyOf(source);
    }

    public static <E> Blocks<E> from(int size, IntFunction<E> value, List<E> previous) {
        if (size < 0) throw new IllegalArgumentException("非法序列长度");
        Blocks<?> old = previous instanceof Blocks<?> b ? b : null;
        int n = (size + WIDTH - 1) >> BITS;
        Object[][] dir = new Object[n][];
        boolean same = old != null && size == old.size;
        for (int k=0; k<n; k++) {
            int base = k << BITS;
            int width = Math.min(size-base, WIDTH);
            Object[] before = old!=null && k<old.chunks.length ? old.chunks[k] : null;
            boolean reuse = before!=null && before.length==width;
            Object[] block = reuse ? before : new Object[width];
            for (int j=0; j<width; j++) {
                E x = Objects.requireNonNull(value.apply(base+j));
                if (reuse && !Objects.equals(x,before[j])) {
                    block=before.clone();
                    reuse=false;
                }
                if (!reuse) block[j]=x;
            }
            dir[k]=block;
            same &= reuse;
        }
        if (same) {
            @SuppressWarnings("unchecked") Blocks<E> b = (Blocks<E>)old;
            return b;
        }
        return new Blocks<>(size,dir);
    }

    /** Upper bound of newly retained entries compared with the previous vector. */
    public int newEntries(List<?> previous) {
        if (this == previous) return 0;
        if (!(previous instanceof Blocks<?> old)) return size;
        int changed=chunks.length;
        for (int i=0;i<chunks.length;i++)
            if (i>=old.chunks.length || old.chunks[i] != chunks[i]) changed+=chunks[i].length;
        return changed;
    }
    @Override public int size() { return size; }
    @SuppressWarnings("unchecked") @Override public E get(int i) {
        Objects.checkIndex(i,size);
        return (E)chunks[i >> BITS][i & (WIDTH-1)];
    }
}
