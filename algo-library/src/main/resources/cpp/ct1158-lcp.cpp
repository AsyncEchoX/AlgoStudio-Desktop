class Solution {
public:
    int longestDecomposition(const string& text) { // @5
        int n = int(text.size()); // @6
        vector<vector<int>> lcp(n + 1, vector<int>(n + 1)); // @7
        for (int i = n - 1; i >= 0; --i) { // @8
            for (int j = n - 1; j > i; --j) { // @9
                if (text[i] == text[j]) { // @10
                    lcp[i][j] = 1 + lcp[i + 1][j + 1]; // @11
                }
            }
        }
        int half = n / 2; // @15
        vector<int> dp(half + 1); // @16
        for (int l = half; l >= 0; --l) { // @17
            int r = n - l; // @18
            if (l < r) { // @19
                dp[l] = 1; // @20
            }
            int limit = (r - l) / 2; // @22
            for (int size = 1; size <= limit; ++size) { // @23
                if (lcp[l][r - size] >= size) { // @24
                    dp[l] = max(dp[l], 2 + dp[l + size]); // @25
                }
            }
        }
        return dp[0]; // @29
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,80);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
return s.longestDecomposition(a);
