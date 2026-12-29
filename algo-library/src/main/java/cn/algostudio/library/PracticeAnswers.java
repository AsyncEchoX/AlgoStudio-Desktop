package cn.algostudio.library;

import cn.algostudio.core.Example;
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.*;
import java.util.regex.Pattern;

/** Check sample output without running a second solution or exposing it to the learner. */
public final class PracticeAnswers {
    private PracticeAnswers() {}
    private static final Pattern NUMBER=Pattern.compile("-?\\d+");

    private static final BigDecimal MILLIONTH=new BigDecimal("0.000001");
    private static final Pattern DECIMAL=Pattern.compile(
            "[+-]?(?:[0-9]+(?:\\.[0-9]*)?|\\.[0-9]+)(?:[Ee][+-]?[0-9]{1,3})?");

    public static boolean matches(String id, Example example, String stdout) {
        String actual=normalize(stdout);
        String expected=normalize(example.expected());
        if (actual.equals(expected)) return true;
        int rank=CodeTop.forProblem(id).map(CodeTop.Entry::rank).orElse(0);
        String input=example.input();
        try {
            return switch(rank) {
                case 16,35,42,58,70,87,208,234,239,422,487,698,838,898 -> sortedEntries(actual).equals(sortedEntries(expected));
                case 37,542,726,795,807,998 -> decimal(actual).compareTo(decimal(expected))==0;
                case 142,642 -> close(expected,actual,decimal(expected).abs().movePointLeft(12));
                case 606,956,992 -> close(expected,actual,MILLIONTH);
                case 843,879,928 -> closeVector(entries(expected),entries(actual));
                case 1042 -> validSpacing(numbers(input),decimal(actual));
                case 86 -> peak(numbers(input),Integer.parseInt(actual));
                case 161 -> expected.equals("[]") ? entries(actual).isEmpty() : courseOrder(input,vector(actual));
                case 180,347 -> parity(vector(expected),vector(actual),rank==180?1:0);
                case 359 -> rearranged(input,actual);
                case 445 -> winningPairs(input,vector(expected),vector(actual));
                case 461 -> parentheses(input,expected,actual);
                case 485 -> robot(input,entries(actual));
                case 540 -> alienAlphabet(input,actual);
                case 562 -> wiggle(numbers(input),vector(actual));
                case 689 -> fairSwap(input,vector(actual));
                case 818 -> targetPair(input,vector(actual));
                case 891 -> alternating(input,actual);
                case 693 -> differences(numbers(input),vector(actual));
                case 783 -> extrema(input,entries(actual));
                case 823 -> ladder(input,entries(actual));
                case 849 -> team(input,vector(expected).length,vector(actual));
                case 876 -> encoded(input,expected,actual);
                case 937 -> divisible(numbers(input),vector(expected).length,vector(actual));
                case 1082 -> userGroups(numbers(input),entries(actual));
                case 1088 -> sortedEntries(actual).equals(sortedEntries(expected));
                case 1090 -> ticketMapping(input,vector(actual));
                case 1101 -> beautiful(Integer.parseInt(input.strip()),vector(actual));
                case 1103 -> sortedEntries(actual).equals(sortedEntries(expected));
                case 1125 -> thirds(numbers(input),vector(actual));
                case 1126 -> happy(numbers(input),expected.length(),actual);
                case 1136 -> close(expected,actual,MILLIONTH);
                case 1148 -> duplicateGroups(actual).equals(duplicateGroups(expected));
                default -> false;
            };
        } catch (IllegalArgumentException invalidAnswer) {
            return false;
        }
    }

    private static BigDecimal decimal(String token) {
        // Exclude NaN, infinity, suffixes and unbounded exponents before doing arithmetic.
        if (token.length()>80 || !DECIMAL.matcher(token).matches()) throw new IllegalArgumentException();
        return new BigDecimal(token);
    }

    private static boolean close(String expected,String actual,BigDecimal tolerance) {
        return decimal(expected).subtract(decimal(actual)).abs().compareTo(tolerance)<=0;
    }

    private static boolean closeVector(List<String> expected,List<String> actual) {
        if (expected.size()!=actual.size()) return false;
        for (int i=0;i<expected.size();i++)
            if (!close(expected.get(i),actual.get(i),MILLIONTH)) return false;
        return true;
    }

    /** Compare with the exact optimum. The displayed answer was rounded up to seven decimals. */
    private static boolean validSpacing(int[] data,BigDecimal value) {
        if (value.signum()<=0 || data.length<3) return false;
        BigDecimal high=value.add(MILLIONTH), low=value.subtract(MILLIONTH);
        BigDecimal budget=BigDecimal.valueOf(data[data.length-1]);
        BigDecimal atMost=BigDecimal.ZERO, strictlyBelow=BigDecimal.ZERO;
        for (int i=1;i<data.length-1;i++) {
            BigDecimal gap=BigDecimal.valueOf((long)data[i]-data[i-1]);
            // Each original gap needs ceil(gap/high)-1 stations for <= high. For < low
            // it needs floor(gap/low), including when gap is exactly divisible by low.
            atMost=atMost.add(gap.divide(high,0,RoundingMode.CEILING).subtract(BigDecimal.ONE));
            if (low.signum()>0) strictlyBelow=strictlyBelow.add(gap.divide(low,0,RoundingMode.FLOOR));
        }
        return atMost.compareTo(budget)<=0 && (low.signum()<=0 || strictlyBelow.compareTo(budget)>0);
    }

    private static String normalize(String s) {
        return s.strip().replace("\r\n","\n").replaceAll(",\\s+",",").replaceAll("[ \\t]+"," ");
    }

    /** Only the built-in input uses loose separators. A submission must print a complete list. */
    private static int[] numbers(String input) {
        return NUMBER.matcher(input).results().mapToInt(m->Integer.parseInt(m.group())).toArray();
    }

    private static int[] vector(String s) {
        return entries(s).stream().mapToInt(Integer::parseInt).toArray();
    }

    private static List<String> entries(String s) {
        if (!s.startsWith("[") || !s.endsWith("]")) throw new IllegalArgumentException();
        var items=new ArrayList<String>();
        if (s.substring(1,s.length()-1).isBlank()) return items;
        int depth=0, start=1;
        for (int i=1; i<s.length(); i++) {
            char c=s.charAt(i);
            if (i==s.length()-1 || (c==',' && depth==0)) {
                if (depth!=0) throw new IllegalArgumentException();
                var item=s.substring(start,i).strip();
                if (item.isEmpty()) throw new IllegalArgumentException();
                items.add(item);
                start=i+1;
            } else if (c=='[') depth++;
            else if (c==']' && --depth<0) throw new IllegalArgumentException();
        }
        return items;
    }

    private static List<String> sortedEntries(String s) {
        var result=entries(s);
        Collections.sort(result);
        return result;
    }

    private static boolean peak(int[] a,int i) {
        return i>=0 && i<a.length && (i==0 || a[i-1]<a[i]) && (i+1==a.length || a[i]>a[i+1]);
    }

    private static boolean courseOrder(String input,int[] order) {
        var lines=input.split("\\R");
        int n=Integer.parseInt(lines[0]);
        if (order.length!=n) return false;
        int[] pos=new int[n];
        for (int i=0; i<n; i++) {
            int v=order[i];
            if (v<0 || v>=n || pos[v]!=0) return false;
            pos[v]=i+1;
        }
        int[] edges=numbers(lines[1]);
        for (int i=0; i<edges.length; i+=2)
            if (pos[edges[i]]<=pos[edges[i+1]]) return false;
        return true;
    }

    private static boolean sameValues(int[] a,int[] b) {
        if (a.length!=b.length) return false;
        Arrays.sort(a);
        Arrays.sort(b);
        return Arrays.equals(a,b);
    }

    private static boolean parity(int[] expected,int[] actual,int first) {
        boolean second=false;
        for (int v:actual) {
            if ((v&1)!=first) second=true;
            else if (second) return false;
        }
        return sameValues(expected,actual);
    }

    private static boolean rearranged(String input,String result) {
        if (input.length()!=result.length()) return false;
        for (int i=1; i<result.length(); i++)
            if (result.charAt(i-1)==result.charAt(i)) return false;
        return sameValues(input.chars().toArray(),result.chars().toArray());
    }

    private static boolean winningPairs(String input,int[] expected,int[] actual) {
        if (actual.length!=expected.length) return false;
        var opponent=numbers(input.split("\\R")[1]);
        int difference=0;
        for (int i=0; i<actual.length; i++) {
            if (actual[i]>opponent[i]) difference++;
            if (expected[i]>opponent[i]) difference--;
        }
        return difference==0 && sameValues(expected,actual);
    }

    private static boolean parentheses(String input,String expected,String actual) {
        if (actual.length()!=expected.length()) return false;
        int balance=0, j=0;
        for (int i=0; i<input.length(); i++) {
            char c=input.charAt(i);
            if (j<actual.length() && actual.charAt(j)==c) {
                j++;
                if (c=='(') balance++;
                else if (c==')' && --balance<0) return false;
            } else if (c!='(' && c!=')') return false;
        }
        return balance==0 && j==actual.length();
    }

    private static boolean differences(int[] params,int[] a) {
        if (a.length!=params[0]) return false;
        boolean[] seen=new boolean[a.length+1];
        var gaps=new HashSet<Integer>();
        for (int i=0; i<a.length; i++) {
            int v=a[i];
            if (v<1 || v>a.length || seen[v]) return false;
            seen[v]=true;
            if (i>0) gaps.add(Math.abs(a[i-1]-v));
        }
        return gaps.size()==params[1];
    }

    private static boolean extrema(String input,List<String> answer) {
        var counts=new HashMap<String,Integer>();
        int index=0;
        for (var command:input.strip().split("\\s+")) {
            if (command.equals("[]")) continue;
            if (command.startsWith("+") || command.startsWith("-")) {
                String key=command.substring(1);
                if (counts.merge(key,command.startsWith("+")?1:-1,Integer::sum)==0) counts.remove(key);
            } else {
                if (index==answer.size()) return false;
                String name=answer.get(index++);
                if (counts.isEmpty()) {
                    if (!name.equals("-")) return false;
                } else {
                    int best=command.equals("min")?Collections.min(counts.values()):Collections.max(counts.values());
                    if (counts.getOrDefault(name,0)!=best) return false;
                }
            }
        }
        return index==answer.size();
    }

    private static boolean ladder(String input,List<String> words) {
        var lines=input.split("\\R");
        if (words.isEmpty() || !words.getFirst().equals(lines[0]) || !words.getLast().equals(lines[1]))
            return false;
        if (lines[0].equals(lines[1])) return words.size()==1;
        var dictionary=new HashSet<>(Arrays.asList(lines[2].split("[\\[\\],，\\s]+")));
        for (int i=1; i<words.size(); i++) {
            String a=words.get(i-1), b=words.get(i);
            if (a.length()!=b.length() || !dictionary.contains(b)) return false;
            int changes=0;
            for (int j=0; j<a.length(); j++) if (a.charAt(j)!=b.charAt(j)) changes++;
            if (changes!=1) return false;
        }
        return true;
    }

    private static boolean team(String input,int minimum,int[] members) {
        if (members.length!=minimum) return false;
        var lines=input.split("\\R");
        var missing=new HashSet<>(Arrays.asList(lines[0].strip().split("\\s+")));
        var distinct=new HashSet<Integer>();
        for (int member:members) {
            if (member<0 || member>=lines.length-2 || !distinct.add(member)) return false;
            missing.removeAll(Arrays.asList(lines[2+member].strip().split("\\s+")));
        }
        return missing.isEmpty();
    }

    private static boolean encoded(String word,String expected,String actual) {
        if (actual.length()!=expected.length() || expected.length()==word.length()) return false;
        var prefixes=new ArrayDeque<String>();
        var repetitions=new ArrayDeque<Integer>();
        String text="";
        for (int i=0; i<actual.length();) {
            char c=actual.charAt(i++);
            if (c>='a' && c<='z') text+=c;
            else if (c==']') {
                if (repetitions.isEmpty() || text.isEmpty()) return false;
                int count=repetitions.pop();
                String prefix=prefixes.pop();
                // Bound the expansion before allocating even for nested, malformed submissions.
                if (count>(word.length()-prefix.length())/text.length()) return false;
                text=prefix+text.repeat(count);
            } else {
                if (c<'1' || c>'9') return false;
                int count=c-'0';
                while (i<actual.length() && actual.charAt(i)>='0' && actual.charAt(i)<='9') {
                    count=10*count+actual.charAt(i++)-'0';
                    if (count>word.length()) return false;
                }
                if (count<2 || i==actual.length() || actual.charAt(i++)!='[') return false;
                prefixes.push(text);
                repetitions.push(count);
                text="";
            }
        }
        return repetitions.isEmpty() && word.equals(text);
    }

    private static boolean divisible(int[] input,int optimum,int[] values) {
        if (values.length!=optimum) return false;
        var available=new HashSet<Integer>();
        for (int v:input) available.add(v);
        int previous=1;
        for (int v:values) {
            if (!available.remove(v) || v%previous!=0) return false;
            previous=v;
        }
        return true;
    }

    private static boolean robot(String input,List<String> steps) {
        int[][] cells=Arrays.stream(input.strip().split(";")).map(PracticeAnswers::numbers).toArray(int[][]::new);
        int rows=cells.length, cols=cells[0].length;
        if (steps.size()!=rows+cols-1) return false;
        int r=0,c=0;
        for (int i=0;i<steps.size();i++) {
            int[] point=vector(steps.get(i));
            if (point.length!=2) return false;
            int y=point[0], x=point[1];
            if (y<r || x<c || y>=rows || x>=cols || y+x!=i || cells[y][x]!=0) return false;
            r=y; c=x;
        }
        return true;
    }

    private static boolean alienAlphabet(String input,String order) {
        String[] words=input.strip().split("\\s+");
        int[] letters=String.join("",words).chars().distinct().toArray();
        if (!sameValues(letters,order.chars().toArray())) return false;
        for (int i=1;i<words.length;i++) {
            String a=words[i-1], b=words[i];
            int k=0;
            while (k<a.length() && k<b.length() && a.charAt(k)==b.charAt(k)) k++;
            if (k==a.length()) continue;
            if (k==b.length() || order.indexOf(a.charAt(k))>order.indexOf(b.charAt(k))) return false;
        }
        return true;
    }

    private static boolean wiggle(int[] input,int[] output) {
        for (int i=1;i<output.length;i++)
            if ((i&1)==1 ? output[i]<output[i-1] : output[i]>output[i-1]) return false;
        return sameValues(input,output);
    }

    private static boolean fairSwap(String input,int[] pair) {
        if (pair.length!=2) return false;
        String[] lines=input.split("\\R");
        int[] a=numbers(lines[0]), b=numbers(lines[1]);
        return Arrays.stream(a).anyMatch(x -> x==pair[0]) && Arrays.stream(b).anyMatch(x -> x==pair[1])
                && Arrays.stream(a).sum()-Arrays.stream(b).sum()==2*(pair[0]-pair[1]);
    }

    private static boolean targetPair(String input,int[] pair) {
        if (pair.length!=2) return false;
        String[] lines=input.split("\\R");
        if ((long)pair[0]+pair[1]!=Integer.parseInt(lines[1])) return false;
        int[] data=numbers(lines[0]);
        int first=Arrays.binarySearch(data,pair[0]);
        if (first<0) return false;
        if (pair[0]!=pair[1]) return Arrays.binarySearch(data,pair[1])>=0;
        return (first>0 && data[first-1]==pair[0]) || (first+1<data.length && data[first+1]==pair[0]);
    }

    private static boolean alternating(String input,String output) {
        if (input.length()!=output.length()) return false;
        for (int i=1;i<output.length();i++)
            if (Character.isDigit(output.charAt(i-1))==Character.isDigit(output.charAt(i))) return false;
        return sameValues(input.chars().toArray(),output.chars().toArray());
    }

    private static boolean userGroups(int[] sizes,List<String> groups) {
        boolean[] assigned=new boolean[sizes.length];
        int count=0;
        for (String group:groups) {
            int[] members=vector(group);
            if (members.length==0) return false;
            for (int id:members) {
                if (id<0 || id>=sizes.length || assigned[id] || sizes[id]!=members.length) return false;
                assigned[id]=true;
                count++;
            }
        }
        return count==sizes.length;
    }

    /** A fixed ticket has one value. Distinct tickets must have distinct permitted values. */
    private static boolean ticketMapping(String input,int[] decoded) {
        String[] fields=input.split("\\R");
        int limit=Integer.parseInt(fields[0]);
        var excluded=new HashSet<Integer>();
        for (int v:numbers(fields[1])) excluded.add(v);
        int[] tickets=numbers(fields[2]);
        if (tickets.length!=decoded.length) return false;
        var mapping=new HashMap<Integer,Integer>();
        var values=new HashSet<Integer>();
        for (int i=0;i<tickets.length;i++) {
            int value=decoded[i];
            if (value<0 || value>=limit || excluded.contains(value)) return false;
            Integer prior=mapping.putIfAbsent(tickets[i],value);
            if (prior==null ? !values.add(value) : prior!=value) return false;
        }
        return true;
    }

    private static boolean beautiful(int n,int[] values) {
        if (values.length!=n) return false;
        int[] position=new int[n+1];
        for (int i=0;i<n;i++) {
            int v=values[i];
            if (v<1 || v>n || position[v]!=0) return false;
            position[v]=i+1;
        }
        for (int i=0;i<n;i++) for (int j=i+2;j<n;j++) {
            int sum=values[i]+values[j];
            if ((sum&1)!=0) continue;
            int middle=position[sum/2]-1;
            if (i<middle && middle<j) return false;
        }
        return true;
    }

    private static boolean thirds(int[] bits,int[] cuts) {
        if (cuts.length!=2) return false;
        int last=cuts[0], start=cuts[1];
        if (last<0 || start>=bits.length || start<2 || last>start-2) return false;
        String value=bitsWithoutLeadingZeros(bits,0,last+1);
        return value.equals(bitsWithoutLeadingZeros(bits,last+1,start))
                && value.equals(bitsWithoutLeadingZeros(bits,start,bits.length));
    }

    private static String bitsWithoutLeadingZeros(int[] bits,int from,int to) {
        while (from<to && bits[from]==0) from++;
        var result=new StringBuilder();
        for (int i=from;i<to;i++) result.append(bits[i]);
        return result.toString();
    }

    private static boolean happy(int[] remaining,int optimum,String word) {
        if (word.length()!=optimum) return false;
        for (int i=0;i<word.length();i++) {
            char c=word.charAt(i);
            if (c<'a' || c>'c' || --remaining[c-'a']<0) return false;
            if (i>=2 && word.charAt(i-1)==c && word.charAt(i-2)==c) return false;
        }
        return true;
    }

    /** Keep group membership and multiplicities, while accepting either path order. */
    private static Map<List<String>,Integer> duplicateGroups(String text) {
        var counts=new HashMap<List<String>,Integer>();
        for (String group:entries(text)) {
            var paths=sortedEntries(group);
            if (paths.size()<2) throw new IllegalArgumentException();
            counts.merge(paths,1,Integer::sum);
        }
        return counts;
    }
}
