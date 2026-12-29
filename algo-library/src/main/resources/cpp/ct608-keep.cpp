class Solution {
public:
    int minDistance(const string& word1, const string& word2) { // @5
        int m = int(word1.size()); // @6
        int n = int(word2.size()); // @7
        vector<int> dp(n + 1); // @8
        for (int i = 1; i <= m; ++i) { // @9
            int diag = 0; // @10
            for (int j = 1; j <= n; ++j) { // @11
                int above = dp[j]; // @12
                if (word1[i - 1] == word2[j - 1]) { // @13
                    dp[j] = diag + 1; // @14
                } else { // @15
                    dp[j] = max(dp[j - 1], above); // @16
                }
                diag = above; // @18
            }
        }
        return m + n - 2 * dp[n]; // @21
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,24);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,24);
for(char ch:b) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
return s.minDistance(a, b);
