class Solution {
public:
    int uniquePaths(int m, int n) { // @5
        vector<vector<int>> dp(m, vector<int>(n)); // @6
        for (int r = 0; r < m; ++r) { // @7
            for (int c = 0; c < n; ++c) { // @8
                if (r == 0 || c == 0) { // @9
                    dp[r][c] = 1; // @10
                } else { // @11
                    dp[r][c] = dp[r-1][c] + dp[r][c-1]; // @12
                }
            }
        }
        return dp[m-1][n-1]; // @16
    }
};
%%
int m = in.range(in.num(), 1, 17);
int n = in.range(in.num(), 1, 17);
return s.uniquePaths(m, n);
