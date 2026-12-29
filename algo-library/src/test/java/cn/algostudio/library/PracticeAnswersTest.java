package cn.algostudio.library;

import cn.algostudio.core.Example;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class PracticeAnswersTest {
    private static void check(int rank,String input,String expected,String other,String... invalid) {
        var example=new Example(input,expected);
        for (var method:CodeTop.atRank(rank).orElseThrow().methods()) {
            String id=method.id();
            assertTrue(PracticeAnswers.matches(id,example,expected+"\r\n"),id);
            assertTrue(PracticeAnswers.matches(id,example,other+"\n"),id+" "+other);
            for (String wrong:invalid)
                assertFalse(PracticeAnswers.matches(id,example,wrong),id+" "+wrong);
        }
    }

    @Test void preserveMultiplicityAndOrderInsideAPath() {
        check(87,"0 1 1\n1","[[0, 1], [0, 1]]","[[0,1],[0,1]]",
                "[[0,1]]","[[0,1],[1,0]]","[[0,1],,[0,1]]","[[0,1],[0,1]] extra");
        check(70,"2 3 6 7\n7","[[2, 2, 3], [7]]","[[7],[2,2,3]]","[[7],[7]]","[[7],[3,2,2]]");
        check(487,"2 3 1 2\n3","[2, 1, 2]","[1,2,2]","[2,1]","[1,1,2]","[2,1,2,]");
        check(86,"1 3 2 5 4","3","1","2","-1","5","1.0","1 extra","9999999999999999");
        check(161,"4\n1 0;2 0;3 1;3 2","[0,1,2,3]","[0,2,1,3]",
                "[1,0,2,3]","[0,2,2,3]","[0,2,1,4]","[0,2,1]","0,2,1,3","[]");
        check(161,"2\n0 1;1 0","[]","[ ]","[1,0]","[0,1]");
    }

    @Test void validateFeasibilityAndOptimality() {
        check(180,"-3 1 2 4","[-3,1,2,4]","[1,-3,4,2]","[1,2,-3,4]","[1,1,4,2]");
        check(347,"1 2 3 4","[2,4,1,3]","[4,2,3,1]","[1,3,2,4]","[4,2,3,5]");
        check(359,"aabb","abab","baba","abba","ababx","abac");
        check(445,"2 3 4\n1 1 3","[2,3,4]","[3,2,4]","[4,2,3]","[5,5,5]","[3,2]");
        check(461,"(a(b)","a(b)","(ab)","ab","a)b(","(ba)","(a(b)");
        check(693,"5\n3","[1,4,2,3,5]","[5,3,2,4,1]","[1,2,3,4,5]","[3,2,4,1]","[5,2,1,4,4]");
        check(783,"+a +b min max +a max -a -a -b min","[a,b,a,-]","[b,a,a,-]",
                "[a,b,b,-]","[c,b,a,-]","[a,b,a]","[a,b,a,-,-]");
        check(823,"hit\ncog\nhot dot dog lot log cog","[hit,hot,dot,dog,cog]","[hit,hot,lot,log,cog]",
                "[hit,cog]","[hit,hot,hog,cog]","[hit,hot,lot,log]","[]");
        check(849,"a b c\n4\na b\nc\nb c\na","[0,1]","[3,2]","[2]","[0,0]","[0,3]","[0,1,2]","[0,4]");
        check(876,"aaaaaaaaaa","10[a]","a9[a]","11[a]","a9[b]","10[]","9[a]a]","9[[]]","99999","10[a");
        check(876,"aaaa","aaaa","aaaa","4[a]");
        check(937,"1 2 3","[1,2]","[1,3]","[1,4]","[2,3]","[1,1]","[1]","[3,1]","[1,2,3]");
    }

    @Test void exactTasksStillRequireTheExpectedAnswer() {
        check(1,"abba","2"," 2 ","3","02","2 3","2\n2","[2]","2.0");
        for (var lesson:Catalog.all()) for (var example:lesson.examples())
            assertTrue(PracticeAnswers.matches(lesson.id(),example,example.expected()+"\n"),lesson.id());
    }
}
