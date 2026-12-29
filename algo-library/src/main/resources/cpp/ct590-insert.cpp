class Solution {
public:
    int kInversePairs(int n, int k) { // @5
        int mod = 1000000007; // @6
        if (k > n * (n - 1) / 2) { // @7
            return 0; // @8
        }
        vector<vector<int>> dp(n + 1, vector<int>(k + 1)); // @10
        dp[0][0] = 1; // @11
        for (int i = 1; i <= n; ++i) { // @12
            for (int j = 0; j <= k; ++j) { // @13
                for (int add = 0; add < i && add <= j; ++add) { // @14
                    dp[i][j] = (dp[i][j] + dp[i-1][j-add]) % mod; // @15
                }
            }
        }
        return dp[n][k]; // @19
    }
};
%%
int n=in.range(in.num(),1,18);
return s.kInversePairs(n,in.range(in.num(),0,100));
