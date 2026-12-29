class Solution {
public:
    int minDistance(const string& word1, const string& word2) { // @5
        int m = int(word1.size()); // @6
        int n = int(word2.size()); // @7
        vector<vector<int>> dp(m + 1, vector<int>(n + 1)); // @8
        for (int i = 1; i <= m; ++i) { // @9
            dp[i][0] = i; // @10
        }
        for (int j = 1; j <= n; ++j) { // @12
            dp[0][j] = j; // @13
        }
        for (int i = 1; i <= m; ++i) { // @15
            for (int j = 1; j <= n; ++j) { // @16
                if (word1[i - 1] == word2[j - 1]) { // @17
                    dp[i][j] = dp[i - 1][j - 1]; // @18
                } else { // @19
                    dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1]); // @20
                }
            }
        }
        return dp[m][n]; // @24
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,24);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,24);
for(char ch:b) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
return s.minDistance(a, b);
