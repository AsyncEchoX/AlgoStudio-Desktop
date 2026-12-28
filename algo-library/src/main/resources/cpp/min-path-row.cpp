class Solution {
public:
    int minPathSum(vector<vector<int>>& a) { // @5
        int m = int(a.size()), n = int(a[0].size()); // @6
        bool trans = n > m; // @7
        int rows = max(m, n), cols = min(m, n); // @8
        vector<int> dp(cols); // @9
        for (int i = 0; i < rows; i++) { // @10
            for (int j = 0; j < cols; j++) { // @11
                int cost = trans ? a[j][i] : a[i][j]; // @12
                int prev = j == 0 ? dp[j] : i == 0 ? dp[j - 1] : min(dp[j - 1], dp[j]); // @13
                dp[j] = cost + prev; // @14
            }
        }
        return dp[cols - 1]; // @17
    }
};
%%
auto grid = in.grid();
in.check(!grid.empty() && !grid[0].empty() && grid.size() <= 10 && grid[0].size() <= 10, "需要 1 × 1 到 10 × 10 的非空网格");
for (const auto& row : grid) for (int x : row) in.range(x, 0, 10000000);
return s.minPathSum(grid);
