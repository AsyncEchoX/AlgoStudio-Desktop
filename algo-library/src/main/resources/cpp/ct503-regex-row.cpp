class Solution {
public:
    bool isMatch(const string& text, const string& pattern) { // @5
        int n = int(pattern.size()); // @6
        vector<bool> dp = vector<bool>(n + 1); // @7
        dp[0] = true; // @8
        for (int j = 2; j < n + 1; ++j) { // @9
            if (pattern[j - 1] == '*') { // @10
                dp[j] = bool(dp[j - 2]); // @11
            }
        }
        for (char ch : text) { // @14
            bool diagonal = bool(dp[0]); // @15
            dp[0] = false; // @16
            for (int j = 1; j < n + 1; ++j) { // @17
                bool old = bool(dp[j]); // @18
                char token = pattern[j - 1]; // @19
                if (token == '*') { // @20
                    char unit = pattern[j - 2]; // @21
                    bool matchOne = unit == '.' || unit == ch; // @22
                    dp[j] = bool(dp[j - 2]) || matchOne && old; // @23
                } else { // @24
                    dp[j] = diagonal && (token == '.' || token == ch); // @25
                }
                diagonal = old; // @27
            }
        }
        return bool(dp[n]); // @30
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
