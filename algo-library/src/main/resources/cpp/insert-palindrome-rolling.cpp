class Solution {
public:
    int minInsertions(const string& text) { // @5
        int n = int(text.size()); // @6
        if (n == 0) { // @7
            return 0; // @8
        }
        vector<int> dp = vector<int>(n); // @10
        for (int i = n - 2; i > -1; --i) { // @11
            int inner = 0; // @12
            for (int j = i + 1; j < n; ++j) { // @13
                int old = dp[j]; // @14
                if (text[i] == text[j]) { // @15
                    dp[j] = inner; // @16
                } else { // @17
                    dp[j] = 1 + std::min(dp[j], dp[j - 1]); // @18
                }
                inner = old; // @20
            }
        }
        return dp[n - 1]; // @23
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 32, "text 长度应在 0 到 32 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.minInsertions(text);
