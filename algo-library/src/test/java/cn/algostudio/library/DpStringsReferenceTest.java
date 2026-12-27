package cn.algostudio.library;

import cn.algostudio.core.*;
import java.util.*;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class DpStringsReferenceTest {
    private final Random random = new Random(72_1143L);

    private Trace check(String id, String input, Object expected) throws Exception {
        Trace h = Catalog.get(id).algorithm().run(input);
        assertEquals(String.valueOf(expected), h.result(), id + " " + input);
        assertTrue(h.last().stack().isEmpty());
        return h;
    }

    private String word(int length) {
        StringBuilder text = new StringBuilder();
        for (int i=0;i<length;i++) text.append((char) ('a'+random.nextInt(3)));
        return text.toString();
    }

    private static String encode(String text) { return text.isEmpty()?"\"\"":text; }

    @Test void lisByAllIndexMasksWithPathValidation() throws Exception {
        for (int trial=0;trial<85;trial++) {
            int[] a = random.ints(random.nextInt(12),-5,6).toArray();
            int longest=0;
            for (int mask=0;mask<1<<a.length;mask++) {
                long previous = Long.MIN_VALUE;
                int length=0;
                for (int i=0;i<a.length;i++) {
                    if ((mask & (1<<i))==0) continue;
                    if(a[i]<=previous){length=0;break;}
                    previous=a[i];
                    length++;
                }
                longest=Math.max(longest,length);
            }
            Trace h=check("lis",Arrays.toString(a),longest);
            List<String> path = h.last().board().lanes().getLast().values();
            assertEquals(longest,path.size());
            int at=0;
            long previous=Long.MIN_VALUE;
            for (String text:path) {
                int value=Integer.parseInt(text);
                assertTrue(value>previous);
                while(at<a.length&&a[at]!=value)at++;
                assertTrue(at<a.length,"复原的值必须来自更晚下标");
                at++;
                previous=value;
            }
            for(int i=0;i<h.size();i++){
                Frame f=h.at(i);
                for(Board.Lane row:f.board().lanes()) {
                    if (!row.name().equals("最小尾值")) continue;
                    long before=Long.MIN_VALUE;
                    for(String value:row.values()){
                        int x=Integer.parseInt(value);
                        assertTrue(x>before,"最小尾值必须严格递增");
                        before=x;
                    }
                    Map<String,Integer> pointers=row.pointers();
                    if (f.op()==Op.COMPARE&&pointers.containsKey("mid")) {
                        int mid=pointers.get("mid");
                        assertTrue(pointers.get("left")<=mid&&mid<pointers.get("right"));
                    }
                }
            }
        }
    }

    private static Set<String> allSubsequences(String text) {
        Set<String> result = new HashSet<>();
        for (int mask=0;mask<(1<<text.length());mask++) {
            StringBuilder s = new StringBuilder();
            for (int i=0;i<text.length();i++) {
                if ((mask&(1<<i))!=0) s.append(text.charAt(i));
            }
            result.add(s.toString());
        }
        return result;
    }

    @Test void lcsBySubsequenceIntersection() throws Exception {
        for(int trial=0;trial<55;trial++){
            String a=word(random.nextInt(8)),b=word(random.nextInt(8));
            Set<String> common=allSubsequences(a);
            common.retainAll(allSubsequences(b));
            int best=common.stream().mapToInt(String::length).max().orElseThrow();
            Trace h=check("lcs",encode(a)+"\n"+encode(b),best);
            String chosen=String.join("",h.last().board().lanes().getLast().values());
            assertEquals(best,chosen.length());
            assertTrue(common.contains(chosen));
        }
    }

    private int bestEdit;

    private void enumerateAlignments(String a,String b,int r,int c,int cost){
        if (cost>=bestEdit) return;
        if (r==a.length()||c==b.length()) {
            bestEdit=Math.min(bestEdit,cost+a.length()-r+b.length()-c);
            return;
        }
        enumerateAlignments(a,b,r+1,c,cost+1);
        enumerateAlignments(a,b,r,c+1,cost+1);
        enumerateAlignments(a,b,r+1,c+1,cost+(a.charAt(r)==b.charAt(c)?0:1));
    }

    @Test void editDistanceAndScriptByAllAlignments() throws Exception {
        for(int trial=0;trial<80;trial++){
            String a=word(random.nextInt(6)),b=word(random.nextInt(6));
            bestEdit=Integer.MAX_VALUE;
            enumerateAlignments(a,b,0,0,0);
            Trace h=check("edit",encode(a)+"\n"+encode(b),bestEdit);
            StringBuilder source=new StringBuilder(),target=new StringBuilder();
            int cost=0;
            for(String action:h.last().board().lanes().getLast().values()){
                if(action.startsWith("保留 ")) {
                    source.append(action.substring(3));
                    target.append(action.substring(3));
                }else if(action.startsWith("删 ")){
                    source.append(action.substring(2));cost++;
                }else if(action.startsWith("插 ")){
                    target.append(action.substring(2));cost++;
                }else{
                    String[] parts=action.split("→");
                    assertEquals(2,parts.length);
                    source.append(parts[0]);target.append(parts[1]);cost++;
                }
            }
            assertEquals(a,source.toString());
            assertEquals(b,target.toString());
            assertEquals(bestEdit,cost);
        }
    }

    @Test void palindromeByDirectReversal() throws Exception {
        for(int trial=0;trial<70;trial++){
            String s=word(random.nextInt(11)),best="";
            for(int i=0;i<s.length();i++) for(int j=i+1;j<=s.length();j++) {
                String slice=s.substring(i,j);
                if (slice.length()>best.length()&&slice.contentEquals(new StringBuilder(slice).reverse())) best=slice;
            }
            Trace h=check("longest-palindrome",encode(s),best);
            Board.Lane sRow=h.last().board().lanes().getFirst();
            assertEquals(best,s.substring(sRow.lo(),sRow.hi()));
        }
    }

    private static boolean valid(String s) {
        int balance=0;
        for(int i=0;i<s.length();i++) {
            balance+=s.charAt(i)=='('?1:-1;
            if(balance<0)return false;
        }
        return balance==0;
    }

    @Test void everyShortParenthesisInputAndEverySubstring() throws Exception {
        for(int n=0;n<=7;n++) for(int mask=0;mask<1<<n;mask++) {
            StringBuilder text=new StringBuilder();
            for(int j=0;j<n;j++)text.append((mask&(1<<j))!=0?'(':')');
            String s=text.toString();
            int best=0;
            for(int i=0;i<n;i++)for(int j=i+1;j<=n;j++) if(valid(s.substring(i,j)))best=Math.max(best,j-i);
            Trace h=check("valid-parens-length",encode(s),best);
            Board.Lane source=h.last().board().lanes().getFirst();
            assertEquals(best,source.hi()-source.lo());
            assertTrue(valid(s.substring(source.lo(),source.hi())));
        }
    }

    private static boolean splitByMasks(String s,Set<String> dictionary){
        if(s.isEmpty())return true;
        for(int mask=0;mask<1<<(s.length()-1);mask++) {
            int start=0;
            boolean ok=true;
            for(int i=0;i<s.length()&&ok;i++){
                if(i+1==s.length()||(mask&(1<<i))!=0) {
                    ok=dictionary.contains(s.substring(start,i+1));
                    start=i+1;
                }
            }
            if(ok)return true;
        }
        return false;
    }

    @Test void wordBreakByEnumeratingAllCuts() throws Exception {
        for(int trial=0;trial<70;trial++){
            String s=word(random.nextInt(10));
            Set<String> dictionary=new LinkedHashSet<>();
            for (int count=random.nextInt(10);count>0;count--) dictionary.add(word(random.nextInt(1,4)));
            String line=dictionary.isEmpty()?"[]":String.join(" ",dictionary);
            boolean expected=splitByMasks(s,dictionary);
            Trace h=check("word-break",encode(s)+"\n"+line,expected);
            if(expected&&!s.isEmpty()) {
                String segmentation=h.last().vars().get("分词");
                List<String> words=Arrays.asList(segmentation.substring(1,segmentation.length()-1).split(", "));
                assertTrue(dictionary.containsAll(words));
                assertEquals(s,String.join("",words));
            }
        }
    }
}
