package cn.algostudio.debugger;

import cn.algostudio.core.Language;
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
    private static final Set<String> PYTHON = Set.of(("and as assert async await break class continue def del " +
            "elif else except finally for from global if import in is lambda nonlocal not or pass raise return " +
            "try while with yield").split(" "));
    private static final Set<String> PY_LITERALS = Set.of("None", "True", "False", "Ellipsis", "NotImplemented");
    private static final Set<String> PY_TYPES = Set.of(("int float complex bool str bytes bytearray memoryview " +
            "list tuple dict set frozenset object slice").split(" "));
    private static final Set<String> PY_PREFIXES = Set.of("r", "b", "u", "f", "t", "rf", "fr", "br", "rb", "rt", "tr");
    private static final Set<String> SQL = Set.of(("select distinct from where as join left right inner outer on " +
            "group by having order asc desc limit offset and or not is in between like exists case when then else end " +
            "over partition with union all update insert into values delete set create temporary table drop primary key " +
            "unique start transaction commit rollback for explain show describe index engine int bigint varchar boolean").split(" "));
    private static final Set<String> SQL_FUNCTIONS = Set.of(("sum count max min avg round coalesce nullif date " +
            "row_count row_number dense_rank rank database").split(" "));
    private final int[] pairs;
    final StyleSpans<Collection<String>> spans;
    private static final String OPEN = "([{", CLOSE = ")]}";

    JavaTokens(String s) { this(s, Language.JAVA); }
    JavaTokens(String s, boolean cpp) { this(s, Language.of(cpp)); }
    JavaTokens(String s, Language language) { this(s, language, false); }
    JavaTokens(String s, Language language, boolean sql) {
        boolean cpp = language == Language.CPP, python = language == Language.PYTHON;
        var keywords = switch (language) {
            case JAVA -> KEYWORDS;
            case CPP -> CPP;
            case PYTHON -> PYTHON;
        };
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
            if (sql ? ch == '#' || s.startsWith("--", start) && (start+2==n || Character.isWhitespace(s.charAt(start+2)))
                    : python ? ch == '#' : s.startsWith("//", start)) {
                int e = s.indexOf('\n', start);
                i = e < 0 ? n : e;
                style = "j-comment";
            } else if (!python && s.startsWith("/*", start)) {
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
            } else if (sql && (quote(ch) || ch=='`')) {
                while (i<n) {
                    char c=s.charAt(i++);
                    if (c=='\\' && i<n) i++;
                    else if (c==ch) {
                        if(i<n && s.charAt(i)==ch)i++;
                        else break;
                    }
                }
                style=ch=='`'?"j-type":"j-string";
            } else if (python && quote(ch)) {
                i = pythonString(s, start, false);
                style = "j-string";
            } else if (quote(ch)) {
                boolean block = !cpp && s.startsWith("\"\"\"", start);
                if (block) i += 2;
                while (i < n) {
                    if (block && s.startsWith("\"\"\"", i)) { i += 3; break; }
                    char c = s.charAt(i++);
                    if (c == '\\' && i < n) i++;
                    else if (!block && (c == ch || c == '\n')) break;
                }
                style = "j-string";
            } else if (ch == '@' && (!python || startsLine(s, start))) {
                while (i < n && (Character.isJavaIdentifierPart(s.charAt(i)) || s.charAt(i) == '.')) i++;
                style = "j-annotation";
            } else if (Character.isJavaIdentifierStart(ch)) {
                while (i < n && Character.isJavaIdentifierPart(s.charAt(i))) i++;
                String word = s.substring(start, i);
                if (sql) {
                    var key=word.toLowerCase(Locale.ROOT);
                    if (SQL.contains(key)) style="j-keyword";
                    else if (SQL_FUNCTIONS.contains(key)) style="j-method";
                    else if (LITERALS.contains(key)) style="j-number";
                } else if (python && word.length() <= 2 && i < n && quote(s.charAt(i))
                        && PY_PREFIXES.contains(word.toLowerCase(Locale.ROOT))) {
                    i = pythonString(s, i, formatted(word));
                    style = "j-string";
                } else if (keywords.contains(word) || python && softKeyword(s, start, i, word)) style = "j-keyword";
                else if (python ? PY_LITERALS.contains(word) : !cpp && LITERALS.contains(word)) style = "j-number";
                else if (Character.isUpperCase(ch) || cpp && STL.contains(word) || python && PY_TYPES.contains(word)) style = "j-type";
                else if (i < n && s.charAt(i) == '(') style = "j-method";
            } else if (python && (Character.isDigit(ch) || ch == '.' && i < n && Character.isDigit(s.charAt(i)))) {
                i = pythonNumber(s, start);
                style = "j-number";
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

    private static boolean startsLine(String s, int index) {
        while (index > 0) {
            char c = s.charAt(--index);
            if (c == '\n') break;
            if (!Character.isWhitespace(c)) return false;
        }
        return true;
    }

    // Names such as "match" and "type" are also legal variables and function names.
    private static boolean softKeyword(String s, int start, int end, String word) {
        if (!(word.equals("match") || word.equals("case") || word.equals("type")) || !startsLine(s, start)) return false;
        while (end < s.length() && (s.charAt(end) == ' ' || s.charAt(end) == '\t')) end++;
        if (end == s.length()) return false;
        if (word.equals("type")) return Character.isUnicodeIdentifierStart(s.charAt(end)) || s.charAt(end) == '_';
        if (s.charAt(end) == '=' || s.charAt(end) == ':') return false;
        // Scan just the remainder of this physical line. Lookahead never crosses another line.
        while (end < s.length() && s.charAt(end) != '\n' && s.charAt(end) != '#') {
            if (s.charAt(end++) == ':') return true;
        }
        return false;
    }

    private static boolean quote(char c) { return c == '\'' || c == '"'; }
    static boolean pythonBlock(String line) {
        int i = 0;
        boolean endsWithColon = false;
        while (i < line.length() && line.charAt(i) != '#') {
            char c = line.charAt(i);
            if (!Character.isWhitespace(c)) endsWithColon = c == ':';
            i = quote(c) ? pythonString(line, i, formattedBefore(line, i)) : i + 1;
        }
        return endsWithColon;
    }
    private static boolean formattedBefore(String text, int quote) {
        int p = quote;
        while (p > 0 && quote - p < 2 && Character.isLetter(text.charAt(p - 1))) p--;
        if (p > 0 && Character.isJavaIdentifierPart(text.charAt(p - 1))) return false;
        String prefix = text.substring(p, quote).toLowerCase(Locale.ROOT);
        return PY_PREFIXES.contains(prefix) && formatted(prefix);
    }
    private static boolean formatted(String prefix) {
        for (int i = 0; i < prefix.length(); i++) {
            if ("fFtT".indexOf(prefix.charAt(i)) >= 0) return true;
        }
        return false;
    }

    /** Quotes may be reused inside a Python f-string or t-string expression. An explicit
     * stack also handles nested, unfinished strings in the editor without recursive calls. */
    private static final class PyString {
        final String delimiter;
        final boolean formatted;
        int depth, formatDepth;
        PyString(String s, int start, boolean formatted) {
            this.formatted = formatted;
            String single = s.substring(start, start + 1);
            String triple = single.repeat(3);
            delimiter = s.startsWith(triple, start) ? triple : single;
        }
    }
    private static int pythonString(String s, int start, boolean formatted) {
        var frames = new ArrayDeque<PyString>();
        frames.push(new PyString(s, start, formatted));
        int i = start + frames.peek().delimiter.length(), n = s.length();
        while (i < n && !frames.isEmpty()) {
            var f = frames.peek();
            char c = s.charAt(i++);
            if (f.depth != 0) {
                if (c == '{') f.depth++;
                else if (c == '}') {
                    if (f.depth == f.formatDepth) f.formatDepth--;
                    f.depth--;
                }
                // A '#' in a format specification, as in {n:#x}, is not a comment.
                // Nested fields may themselves contain expressions and format specs.
                else if (f.depth == f.formatDepth) continue;
                else if (c == ':' && f.depth == f.formatDepth + 1) f.formatDepth++;
                else if (c == '(' || c == '[') f.depth++;
                else if ((c == ')' || c == ']') && f.depth > f.formatDepth + 1) f.depth--;
                else if (quote(c)) {
                    var inner = new PyString(s, i - 1, formattedBefore(s, i - 1));
                    frames.push(inner);
                    i += inner.delimiter.length() - 1;
                } else if (c == '#') {
                    int end = s.indexOf('\n', i);
                    i = end < 0 ? n : end;
                }
            } else if (s.startsWith(f.delimiter, i - 1)) {
                i += f.delimiter.length() - 1;
                frames.pop();
            } else if (c == '\n' && f.delimiter.length() == 1) {
                frames.pop();
            } else if (c == '\\' && i < n && !(f.formatted && s.charAt(i) == '{')) {
                i++;
            } else if (f.formatted && c == '{') {
                if (i < n && s.charAt(i) == '{') i++;
                else f.depth++;
            }
        }
        return i;
    }

    private static int pythonNumber(String s, int i) {
        int n = s.length();
        if (s.charAt(i) == '0' && i + 1 < n && "xXoObB".indexOf(s.charAt(i + 1)) >= 0) {
            int radix = switch (s.charAt(i + 1)) {
                case 'x', 'X' -> 16;
                case 'o', 'O' -> 8;
                default -> 2;
            };
            return digits(s, i + 2, radix);
        }
        i = digits(s, i, 10);
        if (i < n && s.charAt(i) == '.') i = digits(s, i + 1, 10);
        if (i < n && "eE".indexOf(s.charAt(i)) >= 0) {
            i++;
            if (i < n && "+-".indexOf(s.charAt(i)) >= 0) i++;
            i = digits(s, i, 10);
        }
        return i < n && "jJ".indexOf(s.charAt(i)) >= 0 ? i + 1 : i;
    }
    private static int digits(String s, int i, int radix) {
        while (i < s.length() && (s.charAt(i) == '_' || Character.digit(s.charAt(i), radix) >= 0)) i++;
        return i;
    }
}
