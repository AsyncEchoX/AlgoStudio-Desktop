class Solution {
public:
    bool isSubsequence(const string& pattern, const string& text) { // @5
        int i = 0; // @6
        int j = 0; // @7
        while (i < int(pattern.size()) && j < int(text.size())) { // @8
            if (pattern[i] == text[j]) { // @9
                i += 1; // @10
            }
            j += 1; // @12
        }
        return i == int(pattern.size()); // @14
    }
};
%%
auto pattern = in.line();
auto text = in.line();
in.check(0 <= int(pattern.size()) && int(pattern.size()) <= 48, "pattern 长度应在 0 到 48 之间。"s);
for (char symbol : pattern) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(0 <= int(text.size()) && int(text.size()) <= 48, "text 长度应在 0 到 48 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.isSubsequence(pattern, text);
