class Solution {
public:
    int stoneGameV(const vector<int>& stoneValue) { // @5
        int n = int(stoneValue.size()); // @6
        vector<int> sum(n + 1); // @7
        for (int i = 0; i < n; ++i) { // @8
            sum[i + 1] = sum[i] + stoneValue[i]; // @9
        }
        vector<vector<int>> dp(n, vector<int>(n)); // @11
        for (int size = 2; size <= n; ++size) { // @12
            for (int l = 0; l <= n - size; ++l) { // @13
                int r = l + size - 1; // @14
                for (int p = l; p < r; ++p) { // @15
                    int a = sum[p + 1] - sum[l]; // @16
                    int b = sum[r + 1] - sum[p + 1]; // @17
                    if (a <= b) { // @18
                        dp[l][r] = max(dp[l][r], a + dp[l][p]); // @19
                    }
                    if (b <= a) { // @21
                        dp[l][r] = max(dp[l][r], b + dp[p + 1][r]); // @22
                    }
                }
            }
        }
        return dp[0][n - 1]; // @27
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,40);
for(int z:a) in.range(z,1,1000000);
return s.stoneGameV(a);
