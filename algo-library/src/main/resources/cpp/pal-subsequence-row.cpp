class Solution {
public:
    int longestPalindromeSubseq(const string& text) { // @5
        int n = int(text.size()); // @6
        if (n == 0) { // @7
            return 0; // @8
        }
        vector<int> dp = vector<int>(n); // @10
        for (int i = n - 1; i > -1; --i) { // @11
            dp[i] = 1; // @12
            int inner = 0; // @13
            for (int j = i + 1; j < n; ++j) { // @14
                int old = dp[j]; // @15
                if (text[i] == text[j]) { // @16
                    dp[j] = inner + 2; // @17
                } else { // @18
                    dp[j] = std::max(dp[j], dp[j - 1]); // @19
                }
                inner = old; // @21
            }
        }
        return dp[n - 1]; // @24
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 28, "text 长度应在 0 到 28 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.longestPalindromeSubseq(text);
