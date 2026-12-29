class Solution {
public:
    bool isMatch(const string& text, const string& pattern) { // @5
        int i = 0; // @6
        int j = 0; // @7
        int star = -1; // @8
        int saved = 0; // @9
        while (i < int(text.size())) { // @10
            if (j < int(pattern.size()) && (pattern[j] == '?' || pattern[j] == text[i])) { // @11
                i += 1; // @12
                j += 1; // @13
                continue; // @14
            }
            if (j < int(pattern.size()) && pattern[j] == '*') { // @16
                star = j; // @17
                saved = i; // @18
                j += 1; // @19
                continue; // @20
            }
            if (star < 0) { // @22
                return false; // @23
            }
            saved += 1; // @25
            i = saved; // @26
            j = star + 1; // @27
        }
        while (j < int(pattern.size()) && pattern[j] == '*') { // @29
            j += 1; // @30
        }
        return j == int(pattern.size()); // @32
    }
};
%%
auto text = in.line();
auto pattern = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 32, "text 长度应在 0 到 32 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(0 <= int(pattern.size()) && int(pattern.size()) <= 24, "pattern 长度应在 0 到 24 之间。"s);
for (char symbol : pattern) {
    in.check("abcdefghijklmnopqrstuvwxyz?*"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.isMatch(text, pattern);
