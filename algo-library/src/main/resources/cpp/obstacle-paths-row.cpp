class Solution {
public:
    int uniquePathsWithObstacles(vector<vector<int>>& grid) { // @5
        int n = int(grid[0].size()); // @6
        vector<int> dp = vector<int>(n); // @7
        dp[0] = 1; // @8
        for (int i = 0; i < int(grid.size()); ++i) { // @9
            for (int j = 0; j < n; ++j) { // @10
                if (grid[i][j] == 1) { // @11
                    dp[j] = 0; // @12
                } else { // @13
                    if (j > 0) { // @14
                        dp[j] += dp[j - 1]; // @15
                    }
                }
            }
        }
        return dp[n - 1]; // @20
    }
};
%%
auto grid = in.grid();
in.check(1 <= int(grid.size()) && int(grid.size()) <= 10, "矩阵行数超出范围。"s);
for (const auto& rowCheck : grid) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 10, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(0 <= cell && cell <= 1, "请检查矩阵中的值。"s);
    }
}
return s.uniquePathsWithObstacles(grid);
