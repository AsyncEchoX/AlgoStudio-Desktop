package cn.algostudio.library;

import java.net.URI;
import java.util.*;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class TutorialTest {
    @Test void curatedTargetsAcrossSolutionsAndHot100() {
        var groups=new EnumMap<Tutorial.Kind,Integer>(Tutorial.Kind.class);
        var articles=new HashSet<String>();
        int lessons=0;
        for(var l:Catalog.all()){
            var target=Tutorial.of(l.id());
            var question=Question.of(l.id()).text(l);
            assertEquals(target.isPresent(),question.contains("https://programmercarl.com/"),l.id());
            if(target.isEmpty())continue;
            lessons++;
            var t=target.get();
            if(CodeTop.forProblem(l.id()).map(e->e.preferred(l.id())).orElse(true))
                groups.merge(t.kind(),1,Integer::sum);
            var uri=URI.create(t.url());
            assertEquals("https",uri.getScheme());
            assertEquals("programmercarl.com",uri.getRawAuthority());
            assertNull(uri.getQuery());
            assertTrue(t.url().chars().allMatch(c->c>32&&c<127));
            assertTrue(question.contains(t.caption()+" · "+t.url()),l.id());
            articles.add(uri.getPath());
        }
        assertEquals(Catalog.expected("tutorials"),lessons);
        assertEquals(Catalog.expected("articles"),articles.size());
        assertEquals(Map.of(Tutorial.Kind.PROBLEM,Catalog.expected("problemLinks"),
                Tutorial.Kind.TOPIC,Catalog.expected("topicLinks"),Tutorial.Kind.RELATED,Catalog.expected("relatedLinks")),groups);
        assertEquals(81,CodeTop.top100().stream().filter(e->Tutorial.of(e.lessonId()).isPresent()).count());
        assertEquals(Catalog.expected("rankedTutorials"),CodeTop.all().stream().filter(e->Tutorial.of(e.lessonId()).isPresent()).count());
        assertEquals(100,Catalog.hot().size());
        for(var h:Catalog.hot()){
            var l=Catalog.byNumber(h.number()).orElseThrow();
            var t=Tutorial.of(l.id()).orElseThrow(()->new AssertionError(l.id()));
            assertEquals(Tutorial.Kind.PROBLEM,t.kind(),l.id());
        }
    }

    @Test void sectionsAndScopeAreExplicit(){
        assertEquals("_113-路径总和ii",URI.create(Tutorial.of("path-sum-list").orElseThrow().url()).getFragment());
        assertEquals(Tutorial.Kind.TOPIC,Tutorial.of("dfs").orElseThrow().kind());
        assertEquals(Tutorial.Kind.RELATED,Tutorial.of("upper").orElseThrow().kind());
        assertTrue(Tutorial.of("linear").isEmpty());
        for (int rank : List.of(267,342,354,403)) {
            var e=CodeTop.atRank(rank).orElseThrow();
            for (var m : e.methods()) {
                var target=Tutorial.of(m.id()).orElseThrow();
                assertEquals(Tutorial.Kind.PROBLEM,target.kind());
                assertTrue(URI.create(target.url()).getFragment().startsWith("_"+e.key()+"-"));
            }
        }
        assertNotEquals(Tutorial.of("islands-bfs"),Tutorial.of("islands"));
        for(String p:List.of("//example.org/1.html","file:///temp","/hot100/a..b.html",
                "/algo/array/a.html?x=1","/algo/array/a.html#bad/1","/hot100/%2e%2e.html","/hot100/1.html\n"))
            assertThrows(IllegalArgumentException.class,()->new Tutorial(Tutorial.Kind.PROBLEM,"测试",p),p);
    }
}
