class Solution {
public:
    int longestPalindromeSubseq(const string& text) { // @5
        string other = string(text.rbegin(), text.rend()); // @6
        int n = int(text.size()); // @7
        vector<vector<int>> dp = vector<vector<int>>(n + 1, vector<int>(n + 1)); // @8
        for (int i = 1; i < n + 1; ++i) { // @9
            for (int j = 1; j < n + 1; ++j) { // @10
                if (text[i - 1] == other[j - 1]) { // @11
                    dp[i][j] = dp[i - 1][j - 1] + 1; // @12
                } else { // @13
                    dp[i][j] = std::max(dp[i - 1][j], dp[i][j - 1]); // @14
                }
            }
        }
        return dp[n][n]; // @18
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 28, "text 长度应在 0 到 28 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.longestPalindromeSubseq(text);
