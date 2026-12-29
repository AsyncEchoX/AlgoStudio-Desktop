class Solution {
public:
    int minimumDeleteSum(const string& s1, const string& s2) { // @5
        int m = int(s1.size()); // @6
        int n = int(s2.size()); // @7
        vector<vector<int>> dp(m + 1, vector<int>(n + 1)); // @8
        for (int i = 1; i <= m; ++i) { // @9
            dp[i][0] = dp[i - 1][0] + s1[i - 1]; // @10
        }
        for (int j = 1; j <= n; ++j) { // @12
            dp[0][j] = dp[0][j - 1] + s2[j - 1]; // @13
        }
        for (int i = 1; i <= m; ++i) { // @15
            for (int j = 1; j <= n; ++j) { // @16
                if (s1[i - 1] == s2[j - 1]) { // @17
                    dp[i][j] = dp[i - 1][j - 1]; // @18
                } else { // @19
                    int a = dp[i - 1][j] + s1[i - 1]; // @20
                    int b = dp[i][j - 1] + s2[j - 1]; // @21
                    dp[i][j] = min(a, b); // @22
                }
            }
        }
        return dp[m][n]; // @26
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,24);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,24);
for(char ch:b) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
return s.minimumDeleteSum(a, b);
