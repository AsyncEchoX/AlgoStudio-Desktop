class Solution {
public:
    bool isMatch(const string& text, const string& pattern) { // @5
        vector<vector<int>> memo = vector<vector<int>>(int(text.size()) + 1, vector<int>(int(pattern.size()) + 1)); // @6
        bool ok = matchFrom(text, pattern, 0, 0, memo); // @7
        return ok; // @8
    }

    bool matchFrom(const string& text, const string& pattern, int i, int j, vector<vector<int>>& memo) { // @11
        if (j == int(pattern.size())) { // @12
            return i == int(text.size()); // @13
        }
        if (memo[i][j] != 0) { // @15
            return memo[i][j] == 1; // @16
        }
        bool first = i < int(text.size()) && (pattern[j] == '.' || pattern[j] == text[i]); // @18
        bool ok = false; // @19
        if (j + 1 < int(pattern.size()) && pattern[j + 1] == '*') { // @20
            ok = matchFrom(text, pattern, i, j + 2, memo); // @21
            if (!ok && first) { // @22
                ok = matchFrom(text, pattern, i + 1, j, memo); // @23
            }
        } else { // @25
            if (first) { // @26
                ok = matchFrom(text, pattern, i + 1, j + 1, memo); // @27
            }
        }
        memo[i][j] = ok ? 1 : -1; // @30
        return ok; // @31
    }
};
%%
auto text = in.line();
auto pattern = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 18, "text 长度应在 0 到 18 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(0 <= int(pattern.size()) && int(pattern.size()) <= 20, "pattern 长度应在 0 到 20 之间。"s);
for (char symbol : pattern) {
    in.check("abcdefghijklmnopqrstuvwxyz.*"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
for (int p = 0; p < int(pattern.size()); ++p) {
    in.check(pattern[p] != '*' || p > 0 && pattern[p - 1] != '*', "星号必须紧跟一个字母或点号。"s);
}
return s.isMatch(text, pattern);
