class Solution {
public:
    int uniquePaths(int m, int n) { // @5
        int rows = max(m, n), cols = min(m, n); // @6
        vector<int> dp(cols); // @7
        fill(dp.begin(), dp.end(), 1); // @8
        for (int i = 1; i < rows; i++) { // @9
            for (int j = 1; j < cols; j++) { // @10
                dp[j] += dp[j - 1]; // @11
            }
        }
        return dp[cols - 1]; // @14
    }
};
%%
int m = in.range(in.num(), 1, 17);
int n = in.range(in.num(), 1, 17);
return s.uniquePaths(m, n);
