class Solution {
public:
    int minPathSum(const vector<vector<int>>& grid) { // @5
        int m = int(grid.size()), n = int(grid[0].size()); // @6
        vector<vector<int>> dp(m, vector<int>(n)); // @7
        for (int r = 0; r < m; ++r) { // @8
            for (int c = 0; c < n; ++c) { // @9
                int prev; // @10
                if (r == 0 && c == 0) prev = 0; // @11
                else if (r == 0) prev = dp[r][c-1]; // @12
                else if (c == 0) prev = dp[r-1][c]; // @13
                else prev = min(dp[r-1][c], dp[r][c-1]); // @14
                dp[r][c] = prev + grid[r][c]; // @15
            }
        }
        vector<int> route = restore(dp); // @18
        return dp[m-1][n-1]; // @19
    }
private:
    vector<int> restore(const vector<vector<int>>& dp) { // @22 引用读取原表，沿较小前驱逆向恢复路线
        int n = int(dp[0].size()); // @23
        int r = int(dp.size()) - 1, c = n - 1; // @24
        vector<int> route; // @25
        while (true) { // @26
            route.push_back(r * n + c); // @27
            if (r == 0 && c == 0) break; // @28
            if (c == 0 || (r > 0 && dp[r-1][c] <= dp[r][c-1])) { // @29
                --r; // @30
            } else { // @31
                --c; // @32
            }
        }
        reverse(route.begin(), route.end()); // @35
        return route; // @36
    }
};
%%
auto grid = in.grid();
in.check(!grid.empty() && !grid[0].empty() && grid.size() <= 10 && grid[0].size() <= 10, "需要 1 × 1 到 10 × 10 的非空网格");
for (const auto& row : grid) for (int x : row) in.range(x, 0, 10000000);
return s.minPathSum(grid);
