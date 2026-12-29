class Solution {
public:
    int minimumDeleteSum(const string& s1, const string& s2) { // @5
        int m = int(s1.size()); // @6
        int n = int(s2.size()); // @7
        int sum = 0; // @8
        for (int i = 0; i < m; ++i) { // @9
            sum += s1[i]; // @10
        }
        for (int j = 0; j < n; ++j) { // @12
            sum += s2[j]; // @13
        }
        vector<int> dp(n + 1); // @15
        for (int i = 1; i <= m; ++i) { // @16
            int diag = 0; // @17
            for (int j = 1; j <= n; ++j) { // @18
                int old = dp[j]; // @19
                if (s1[i - 1] == s2[j - 1]) { // @20
                    dp[j] = diag + s1[i - 1]; // @21
                } else { // @22
                    dp[j] = max(old, dp[j - 1]); // @23
                }
                diag = old; // @25
            }
        }
        return sum - 2 * dp[n]; // @28
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,24);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,24);
for(char ch:b) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
return s.minimumDeleteSum(a, b);
