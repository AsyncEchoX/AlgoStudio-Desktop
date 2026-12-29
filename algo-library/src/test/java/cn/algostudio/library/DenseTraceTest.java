package cn.algostudio.library;

import cn.algostudio.core.*;
import cn.algostudio.engine.TraceBuilder;
import org.junit.jupiter.api.Test;
import java.util.*;
import java.util.stream.*;
import static org.junit.jupiter.api.Assertions.*;

/** Extremes of the advertised playback range. Validate both the computation and its observable state. */
final class DenseTraceTest {
    private static List<CodeTop.Method> methods(int rank) {
        return CodeTop.atRank(rank).orElseThrow().methods();
    }

    private static Trace check(String id,String input) throws Exception {
        var lesson=Catalog.get(id);
        var t=lesson.algorithm().run(input);
        assertEquals(Op.START,t.at(0).op(),id);
        assertEquals(Op.OUTPUT,t.last().op(),id);
        assertTrue(t.last().stack().isEmpty(),id);
        assertTrue(t.size()<=TraceBuilder.MAX_EVENTS,id);
        var cpp=CppCatalog.get(id);
        var py=PythonCatalog.get(id);
        var u=CppCatalog.unit(id);
        for(int i=0;i<t.size();i++){
            var f=t.at(i);
            assertEquals(i+1,f.number(),id);
            assertTrue(lesson.notes().containsKey(f.line()),id);
            assertTrue(cpp.notes().containsKey(u.locate(f.line())),id);
            assertTrue(py.notes().containsKey(PythonCatalog.locate(id,f.line())),id);
        }
        return t;
    }

    private static Stream<Frame> frames(Trace t){
        return IntStream.range(0,t.size()).mapToObj(t::at);
    }

    @Test void lastInFirstOutActionsAndMazeTraversalOrderMatchTheListing() throws Exception {
        for (String id: List.of("ct614-stack", "ct709-stack", "ct730-lazy", "ct735-islands", "ct925-stacks")) {
            var lesson=Catalog.get(id);
            var lines=lesson.solution().lines().toList();
            var seen=EnumSet.noneOf(Op.class);
            for (var ex:lesson.examples()) {
                var trace=check(id,ex.input());
                for (int i=0;i<trace.size();i++) {
                    var frame=trace.at(i);
                    String source=lines.get(frame.line()-1);
                    String label=id+" L"+frame.line();
                    assertNotEquals(Op.ENQUEUE,frame.op(),label);
                    assertNotEquals(Op.DEQUEUE,frame.op(),label);
                    if (source.contains(".addLast(")) assertEquals(Op.PUSH,frame.op(),label);
                    if (source.contains(".removeLast(")) assertEquals(Op.POP,frame.op(),label);
                    seen.add(frame.op());
                }
            }
            assertTrue(seen.containsAll(EnumSet.of(Op.PUSH,Op.POP)),id);
        }
        String input="0 0;0 0\n0 1\n1 0";
        var breadth=check("ct614-queue",input);
        var depth=check("ct614-stack",input);
        assertEquals("true",breadth.result());
        assertEquals(breadth.result(),depth.result());
        // From the upper right, down is discovered before left.
        assertEquals(List.of("1","3","0","2"),frames(breadth).filter(f->f.op()==Op.DEQUEUE)
                .map(f->f.vars().get("id")).toList());
        assertEquals(List.of("1","0","2"),frames(depth).filter(f->f.op()==Op.POP)
                .map(f->f.vars().get("id")).toList());
        for (var lang:Language.values()) {
            var notes=Catalog.get("ct614-stack",lang).notes().values();
            assertFalse(notes.stream().anyMatch(s->s.contains("队首")||s.contains("入队")));
        }
    }

    @Test void eitherDirectionOfWordSearchAndDictionarySearchRespectsTheWholeGrid() throws Exception {
        String grid="AAAAA AAAAA AAAAA AAAAC AAACB\n";
        for(var m:methods(370)){
            var trace=check(m.id(),grid+"AAAAAAB");
            assertEquals("false",trace.result());
            if (m.id().endsWith("-mask"))
                assertTrue(frames(trace).anyMatch(f->f.explanation().contains("折叠")));
            assertEquals("true",check(m.id(),grid+"BC").result());
        }
        for(var m:methods(435)){
            var trace=check(m.id(),grid.toLowerCase(Locale.ROOT)+"aaaaaab aaaaab aaaab aaab aab ab b");
            assertEquals("[b]",trace.result());
            assertTrue(frames(trace).anyMatch(f->f.explanation().contains("折叠")));
        }
    }

    @Test void everyHistogramIntervalRemainsVisible() throws Exception {
        var trace=check("histogram-expand","10000 ".repeat(128).strip());
        assertEquals("1280000",trace.result());
        Set<String> widths=new HashSet<>();
        frames(trace).map(Frame::vars).filter(v->v.containsKey("area")&&v.containsKey("right"))
                .forEach(v->widths.add(v.get("left")+":"+v.get("right")));
        assertEquals(128*129/2,widths.size());
        for(int l=0;l<128;l++)
            for(int r=l;r<128;r++) assertTrue(widths.contains(l+":"+r));
    }

    @Test void allEightQueenBoardsAreDistinctAndLegal() throws Exception {
        for(var m:methods(339)){
            var trace=check(m.id(),"8");
            String output=trace.result();
            var boards=output.substring(2,output.length()-2).split("\\], \\[");
            assertEquals(92,boards.length);
            assertEquals(92,new HashSet<>(Arrays.asList(boards)).size());
            for(String board:boards){
                String[] rows=board.split(", ");
                assertEquals(8,rows.length);
                Set<Integer> cols=new HashSet<>(),left=new HashSet<>(),right=new HashSet<>();
                for(int i=0;i<8;i++){
                    int j=rows[i].indexOf('Q');
                    assertEquals(8,rows[i].length());
                    assertTrue(j>=0 && j==rows[i].lastIndexOf('Q'));
                    assertTrue(cols.add(j) && left.add(i-j) && right.add(i+j));
                }
            }
            assertTrue(frames(trace).flatMap(f->f.board().grids().stream())
                    .anyMatch(g->g.rows()==8&&g.cols()==8&&g.values().contains("Q")));
        }
        for(var m:methods(473))assertEquals("352",check(m.id(),"9").result());
    }

    @Test void largeOutputsAreOnlyAbbreviatedInTheDrawing() throws Exception {
        String numbers=IntStream.range(1,1000).boxed().toList().toString();
        for(var m:methods(416))assertEquals(numbers,check(m.id(),"3").result());
        for(var m:methods(463)){
            String answer=check(m.id(),"-4 -3 -2 -1 0 1 2 3").result();
            String[] subsets=answer.substring(2,answer.length()-2).split("\\], \\[");
            assertEquals(256,subsets.length);
            assertEquals(256,new HashSet<>(Arrays.asList(subsets)).size());
        }
        String products=Collections.nCopies(42,941480149401L).toString();
        for(var m:methods(441))assertEquals(products,check(m.id(),"99*99*99*99*99*99").result());
        for(var m:methods(378))assertEquals(Collections.nCopies(15,9).toString(),
                check(m.id(),"9 9 9 9 9 9 9 9\n9 9 9 9 9 9 9 9\n15").result());
    }

    @Test void crossLanguageRoundingAndBreadthFirstLayers() throws Exception {
        for(var m:methods(472))assertEquals("[128.000000, 0.007812, 1.000000, -1.000000]",
                check(m.id(),"a b c d b c\n8 2 8\na d d a b b u a").result());
        for(var m:methods(315))assertEquals("20",check(m.id(),"[]\n5555").result());
        for(var m:methods(494)){
            var t=check(m.id(),"1 3;0 2;1 3;0 2");
            assertEquals("true",t.result());
            assertEquals("false",check(m.id(),"1 2;0 2;0 1").result());
            if(!m.id().endsWith("-union")){
                assertTrue(frames(t).flatMap(f->f.board().networks().stream()).anyMatch(g->
                        g.nodes().stream().filter(v->v.label().endsWith(" A")).count()==2
                        && g.nodes().stream().filter(v->v.label().endsWith(" B")).count()==2));
            }
        }
        for(var lesson:Catalog.all()){
            assertFalse(lesson.acm().contains("__view"),lesson.id());
            assertFalse(lesson.template().contains("__view"),lesson.id());
        }
    }

    @Test void inPlaceReturnMatchesTheExecutedExitInEveryLanguage() throws Exception {
        String id="matrix-zeroes-flags";
        var empty=check(id,"[]");
        var filled=check(id,"1 1 1;1 0 1;1 1 1");
        assertEquals("[]",empty.result());
        assertEquals("[[1, 0, 1], [0, 0, 0], [1, 0, 1]]",filled.result());
        for(var trace:List.of(empty,filled)){
            var returned=trace.at(trace.size()-2);
            assertEquals(Op.RETURN_FUNCTION,returned.op());
            assertEquals(returned.line(),trace.last().line());
        }
        int early=empty.last().line(),normal=filled.last().line();
        assertTrue(early<normal);
        assertTrue(CppCatalog.unit(id).locate(early)<CppCatalog.unit(id).locate(normal));
        assertTrue(PythonCatalog.locate(id,early)<PythonCatalog.locate(id,normal));
    }

    @Test void binarySearchRetainsBothEndsAndFindsTheFirstMatchingIndex() throws Exception {
        for(var m:methods(300)){
            for(String[] sample:List.of(new String[]{"1 1 2 1\n1","0"},
                    new String[]{"5 5 1 2 3 3 3 4\n3","4"},new String[]{"9 1 1 1 1\n1","1"},
                    new String[]{"2 3 4 5 1\n1","4"},new String[]{"1 1 1\n2","-1"},
                    new String[]{"-2\n-2","0"},new String[]{"[]\n0","-1"})){
                assertEquals(sample[1],check(m.id(),sample[0]).result(),m.id());
            }
        }
        for(var m:methods(301)){
            assertEquals("0",check(m.id(),"1 3 5 3 1\n1").result());
            assertEquals("2",check(m.id(),"1 3 5 3 1\n5").result());
            assertEquals("4",check(m.id(),"1 3 5 3 0\n0").result());
        }
        assertEquals("[1, 2]",check("two-sorted-search","2 5\n7").result());
        for(String id:List.of("matrix-rows","ct165-matrix-rows")){
            assertEquals("true",check(id,"1 2 3;2 3 4\n4").result());
            assertEquals("false",check(id,"1\n2").result());
        }
    }

    @Test void lineCommentEndsExactlyOneLineAndBlockCommentsCanJoinLines() throws Exception {
        for(var m:methods(381)){
            assertEquals("[xz, b, c]",check(m.id(),"5\nx/*\n*/z// y\n//\nb/**/\nc").result());
            assertEquals("[]",check(m.id(),"2\n//\n//abc").result());
        }
    }
}
