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

    @Test void checkNumericFormatsAndTolerances() {
        check(37,"1 3\n2","2.0","2","2.000001","[2]","2 0");
        check(642,"2.1\n3","9.261000000000001","9.261","9.262","Infinity","NaN");
        check(606,"7 7\n1","7.0","7.000001","7.0000011","7e1000000000","7d","0x1.cp2");
        check(992,"0.5\n1","0.5","5e-1","0.499998",".","1e-");
        check(843,"0 0 2 2\n0 2 2 0","[1.0, 1.0]","[1, 1.000001]",
                "[1,1.000002]","[1]","[1,1,0]","[1, NaN]","1,1");
        check(928,"","[13.0,8.0]","[13,8]","[8,13]","[13.01,8]");
        check(1042,"0 10 14\n1","5.0","5.000001","4.9999989","5.0000011","5.0 5","NaN");
        check(1042,"0 10\n2","3.3333334","3.33333234","3.33333233","3.3333344","0","-1");
        check(1042,"0 100000000\n1","5.0E7","50000000","50000001");
        // These are formatted strings, even though the underlying value is numeric.
        check(1044,"","1.000"," 1.000 ","1","1.0","1.0000");
    }

    @Test void exactTasksStillRequireTheExpectedAnswer() {
        check(1,"abba","2"," 2 ","3","02","2 3","2\n2","[2]","2.0");
        for (var lesson:Catalog.all()) for (var example:lesson.examples())
            assertTrue(PracticeAnswers.matches(lesson.id(),example,example.expected()+"\n"),lesson.id());
    }

    @Test void acceptEquivalentResultsAndPreserveMultiplicities() {
        check(208,"1 2 2 1\n1 2","[1,2]","[2,1]","[1,2,2]","[1,3]");
        check(234,"1 2 1 3 2 5","[3,5]","[5,3]","[3,3]","[2,5]");
        check(422,"1 1 2\n1 1 2","[1,1,2]","[2,1,1]","[1,2]","[2,2,1]");
        check(485,"0 0 0;0 1 0;0 0 0","[[0,0],[1,0],[2,0],[2,1],[2,2]]",
                "[[0,0],[0,1],[0,2],[1,2],[2,2]]","[[0,0],[1,0],[1,1],[1,2],[2,2]]",
                "[[0,0],[0,2],[0,2],[1,2],[2,2]]","[[0,0],[0,1],[0,2],[1,2],[2,3]]","[]");
        check(540,"ab ac","abc","bac","acb","bc","bcaa","xbc");
        check(540,"abc ab",""," ","abc","bac");
        check(540,"z x z",""," ","zx","xz");
        check(562,"3 5 2 1 6 4","[1,3,2,5,4,6]","[3,5,1,4,2,6]","[1,2,3,4,5,6]","[1,3,2,5,4,5]");
        check(689,"1 2\n2 3","[1,2]","[2,3]","[1,3]","[0,1]","[2,1]","[2,3,3]");
        check(698,"2","[[1,2],[2,1]]","[[2,1],[1,2]]","[[1,2],[1,2]]","[[1,2]]");
        check(818,"1 2 3 4\n5","[1,4]","[3,2]","[2,4]","[0,5]","[5]");
        check(818,"1 2 3\n4","[1,3]","[3,1]","[2,2]");
        check(818,"1 2 2 3\n4","[1,3]","[2,2]","[0,4]");
        check(838,"5 3","[3,5]","[5,3]","[3]","[5,5]");
        check(891,"a0b1c2","a0b1c2","2a0c1b","ab1c02","a0a1c2","a0b1c3","");
        check(898,"mass as hero superhero","[as,hero]","[hero,as]","[hero]","[hero,hero]");
    }

    @Test void groupsChessAndRepeatableDraws() {
        check(1082,"2 2 2 2","[[0,1],[2,3]]","[[3,1],[2,0]]",
                "[[0,1],[2,1]]","[[0,1]]","[[0,1,2],[3]]","[[0,1],[2,3],[]]","[[0,1],[2,4]]");
        check(1088,"","[[0,1],[1,0],[3,3]]","[[3,3],[0,1],[1,0]]",
                "[[3,3],[1,0],[1,0]]","[[0,1],[1,0]]","[[0,1],[1,0],[3,4]]");
        check(1090,"7\n2 3 5\n0 1 2 3 2","[0,1,6,4,6]","[0,1,4,6,4]",
                "[0,1,2,6,2]","[0,1,4,6,6]","[0,1,4,4,4]","[0,1,4,7,4]","[-1,1,4,6,4]","[0,1,6,4]");
        check(1090,"1\n[]\n0 0","[0,0]","[0, 0]","[0,1]","[0]");
    }

    @Test void orderMayChangeBetweenPathsButNotWithinAPath() {
        check(1103,"ab\nba\nab aa bb ba","[[ab,aa,ba],[ab,bb,ba]]","[[ab,bb,ba],[ab,aa,ba]]",
                "[[ab,ba,aa],[ab,bb,ba]]","[[ab,aa,ba]]","[[ab,bb,ba],[ab,bb,ba]]");
    }

    @Test void forbidArithmeticProgressionsAcrossDistantPositions() {
        check(1101,"4","[1,3,2,4]","[4,2,3,1]","[1,4,2,3]","[1,3,1,4]","[1,2,3,4]","[1,3,2,5]","[1,2]");
    }

    @Test void validThreeWaySplitsAndOptimalHappyWords() {
        check(1125,"0 0 0 0","[0,2]","[1,3]","[0,1]","[-1,-1]","[0,4]","[0,2,3]","[2147483647,2]");
        check(1125,"1 0 1 0 1","[0,3]","[0, 3]","[1,3]","[0,4]","[2,4]");
        check(1125,"1 1 0 1 1","[-1,-1]","[-1, -1]","[0,2]","[1,3]");
        check(1126,"1\n1\n1","abc","cba","aa","aab","ABC","acb!");
        check(1126,"3\n2\n0","aabab","ababa","aab","aaabb","aabca","baabb");
    }

    @Test void fixedLengthAveragesAllowRounding() {
        check(1136,"0 0 1\n3","0.3333333333333333","0.333333","0.333","-0.333333","1/3");
    }

    @Test void duplicateFilesMayChangeBothOrdersButNotGroupMembership() {
        check(1148,"a 1.x(p) 2.x(q);b 3.x(p) 4.x(q)",
                "[[a/1.x,b/3.x],[a/2.x,b/4.x]]","[[b/4.x,a/2.x],[b/3.x,a/1.x]]",
                "[[a/1.x,b/4.x],[a/2.x,b/3.x]]","[[a/1.x,b/3.x],[a/1.x,b/3.x]]",
                "[[a/1.x,b/3.x],[a/2.x]]","[[a/1.x,b/3.x,a/2.x,b/4.x]]",
                "[[a/1.x,b/3.x],[a/2.x,b/4.x],[a/1.x,b/3.x]]","[[a/1.x,b/3.x],notAList]");
        check(1148,"a 1.x(p) 2.x(q)","[]","[ ]","[[]]","[a/1.x,a/2.x]","[[a/1.x]]");
    }
}
