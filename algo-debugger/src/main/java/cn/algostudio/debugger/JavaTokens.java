package cn.algostudio.debugger;

import org.fxmisc.richtext.model.StyleSpans;
import org.fxmisc.richtext.model.StyleSpansBuilder;

import java.util.*;

/** Linear, forgiving colour lexer. The compiler, never this lexer, defines execution semantics. */
final class JavaTokens {
    private static final Set<String> KEYWORDS = Set.of(("abstract assert boolean break byte case catch char " +
            "class const continue default do double else enum extends final finally float for goto if implements " +
            "import instanceof int interface long native new package private protected public return short " +
            "static strictfp super switch synchronized this throw throws transient try void volatile while " +
            "yield var record sealed permits when").split(" "));
    private static final Set<String> LITERALS = Set.of("true", "false", "null");
    private static final Set<String> CPP = Set.of(("alignas alignof and and_eq asm auto bitand bitor bool break case " +
            "catch char char8_t char16_t char32_t class compl concept const consteval constexpr constinit const_cast " +
            "continue co_await co_return co_yield decltype default delete do double dynamic_cast else enum explicit export " +
            "extern false float for friend goto if inline int long mutable namespace new noexcept not not_eq nullptr " +
            "operator or or_eq private protected public register reinterpret_cast requires return short signed sizeof " +
            "static static_assert static_cast struct switch template this thread_local throw true try typedef typeid " +
            "typename union unsigned using virtual void volatile wchar_t while xor xor_eq final override import module").split(" "));
    private static final Set<String> STL = Set.of(("std vector array list forward_list deque map set unordered_map " +
            "unordered_set multimap multiset stack queue priority_queue string string_view pair tuple optional variant " +
            "bitset span unique_ptr shared_ptr size_t int8_t int16_t int32_t int64_t uint8_t uint16_t uint32_t uint64_t").split(" "));
    private final int[] pairs;
    final StyleSpans<Collection<String>> spans;
    private static final String OPEN = "([{", CLOSE = ")]}";

    JavaTokens(String s) { this(s, false); }
    JavaTokens(String s, boolean cpp) {
        int n = s.length();
        pairs = new int[n];
        Arrays.fill(pairs, -2);
        Deque<Integer> stack = new ArrayDeque<>();
        var styles = new StyleSpansBuilder<Collection<String>>();
        int previous = 0;
        for (int i = 0; i < n; ) {
            int start = i;
            char ch = s.charAt(i++);
            String style = null;
            if (s.startsWith("//", start)) {
                int e = s.indexOf('\n', start);
                i = e < 0 ? n : e;
                style = "j-comment";
            } else if (s.startsWith("/*", start)) {
                int e = s.indexOf("*/", start + 2);
                i = e < 0 ? n : e + 2;
                style = "j-comment";
            } else if (cpp && ch == '#') {
                while (i < n && (s.charAt(i) == ' ' || s.charAt(i) == '\t')) i++;
                while (i < n && Character.isLetter(s.charAt(i))) i++;
                style = "j-annotation";
            } else if (cpp && ch == 'R' && i < n && s.charAt(i) == '"') {
                int opening = s.indexOf('(', i + 1);
                if (opening > i && opening - i <= 17) {
                    String end = ")" + s.substring(i + 1, opening) + "\"";
                    int closing = s.indexOf(end, opening + 1);
                    i = closing < 0 ? n : closing + end.length();
                    style = "j-string";
                }
            } else if (ch == '"' || ch == '\'') {
                boolean block = !cpp && s.startsWith("\"\"\"", start);
                if (block) i += 2;
                while (i < n) {
                    if (block && s.startsWith("\"\"\"", i)) { i += 3; break; }
                    char c = s.charAt(i++);
                    if (c == '\\' && i < n) i++;
                    else if (!block && (c == ch || c == '\n')) break;
                }
                style = "j-string";
            } else if (ch == '@') {
                while (i < n && (Character.isJavaIdentifierPart(s.charAt(i)) || s.charAt(i) == '.')) i++;
                style = "j-annotation";
            } else if (Character.isJavaIdentifierStart(ch)) {
                while (i < n && Character.isJavaIdentifierPart(s.charAt(i))) i++;
                String word = s.substring(start, i);
                if ((cpp ? CPP : KEYWORDS).contains(word)) style = "j-keyword";
                else if (!cpp && LITERALS.contains(word)) style = "j-number";
                else if (Character.isUpperCase(ch) || cpp && STL.contains(word)) style = "j-type";
                else if (i < n && s.charAt(i) == '(') style = "j-method";
            } else if (Character.isDigit(ch)) {
                while (i < n && (Character.isLetterOrDigit(s.charAt(i)) || s.charAt(i) == '_' || s.charAt(i) == '.'
                        || cpp && s.charAt(i) == '\'')) i++;
                style = "j-number";
            } else if (OPEN.indexOf(ch) >= 0) {
                pairs[start] = -1;
                stack.push(start);
            } else if (CLOSE.indexOf(ch) >= 0) {
                pairs[start] = -1;
                if (!stack.isEmpty() && OPEN.indexOf(s.charAt(stack.peek())) == CLOSE.indexOf(ch)) {
                    pairs[start] = stack.pop();
                    pairs[pairs[start]] = start;
                }
            }
            if (style != null) {
                if (start > previous) styles.add(List.of(), start - previous);
                styles.add(List.of(style), i - start);
                previous = i;
            }
        }
        if (n == 0 || previous < n) styles.add(List.of(), n - previous);
        spans = styles.create();
    }

    int pair(int offset) {
        return offset < 0 || offset >= pairs.length ? -2 : pairs[offset];
    }
}
