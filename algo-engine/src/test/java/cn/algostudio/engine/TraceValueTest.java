package cn.algostudio.engine;

import java.util.*;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class TraceValueTest {
    @Test void coordinatesAndNestedValuesAreStable() {
        var p=new int[]{3,4};
        var queue=new ArrayDeque<int[]>();
        queue.add(p);
        queue.add(new int[]{1,2});
        assertEquals("[[3, 4], [1, 2]]",TraceBuilder.print(queue));
        assertEquals("{path=[[3, 4], [1, 2]]}",TraceBuilder.print(Map.of("path",queue)));
        var values=new ArrayList<Object>();
        values.add(p);
        values.add(p);
        values.add(values);
        assertEquals("[[3, 4], [3, 4], …]",TraceBuilder.print(values));
        assertEquals("[1, 2, 3]",TraceBuilder.print(new int[]{1,2,3}));
        assertEquals("[a, b]",TraceBuilder.print(new char[]{'a','b'}));
    }
}
