class Solution {
public:
    int numOfArrays(int n, int m, int k) { // @5
        int mod = 1000000007; // @6
        vector<vector<long long>> dp(k + 1, vector<long long>(m + 1)); // @7
        dp[0][0] = 1; // @8
        for (int size = 1; size <= n; ++size) { // @9
            vector<vector<long long>> next(k + 1, vector<long long>(m + 1)); // @10
            for (int c = 1; c <= k; ++c) { // @11
                long long prefix = 0; // @12
                for (int v = 1; v <= m; ++v) { // @13
                    prefix = (prefix + dp[c - 1][v - 1]) % mod; // @14
                    long long keep = dp[c][v] * v; // @15
                    next[c][v] = (keep + prefix) % mod; // @16
                }
            }
            dp = next; // @19
        }
        long long total = 0; // @21
        for (int v = 1; v <= m; ++v) { // @22
            total = (total + dp[k][v]) % mod; // @23
        }
        return int(total); // @25
    }
};
%%
int a=in.range(in.num(),1,20);
int b=in.range(in.num(),1,20);
int c=in.range(in.num(),0,20);
in.range(c,0,a);
return s.numOfArrays(a, b, c);
