class Solution {
public:
    bool isMatch(const string& text, const string& pattern) { // @5
        int n = int(pattern.size()); // @6
        vector<bool> dp = vector<bool>(n + 1); // @7
        dp[0] = true; // @8
        for (int j = 1; j < n + 1; ++j) { // @9
            dp[j] = bool(dp[j - 1]) && pattern[j - 1] == '*'; // @10
        }
        for (char ch : text) { // @12
            bool diagonal = bool(dp[0]); // @13
            dp[0] = false; // @14
            for (int j = 1; j < n + 1; ++j) { // @15
                bool old = bool(dp[j]); // @16
                if (pattern[j - 1] == '*') { // @17
                    dp[j] = bool(dp[j - 1]) || old; // @18
                } else { // @19
                    dp[j] = diagonal && (pattern[j - 1] == '?' || pattern[j - 1] == ch); // @20
                }
                diagonal = old; // @22
            }
        }
        return bool(dp[n]); // @25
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
