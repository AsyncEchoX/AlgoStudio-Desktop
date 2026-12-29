class Solution {
public:
    int uniquePathsWithObstacles(vector<vector<int>>& grid) { // @5
        vector<vector<int>> memo = vector<vector<int>>(int(grid.size()), vector<int>(int(grid[0].size()))); // @6
        for (int i = 0; i < int(grid.size()); ++i) { // @7
            fill(memo[i].begin(), memo[i].end(), -1); // @8
        }
        int total = ways(grid, int(grid.size()) - 1, int(grid[0].size()) - 1, memo); // @10
        return total; // @11
    }

    int ways(vector<vector<int>>& grid, int i, int j, vector<vector<int>>& memo) { // @14
        if (i < 0 || j < 0 || grid[i][j] == 1) { // @15
            return 0; // @16
        }
        if (i == 0 && j == 0) { // @18
            return 1; // @19
        }
        if (memo[i][j] >= 0) { // @21
            return memo[i][j]; // @22
        }
        int up = ways(grid, i - 1, j, memo); // @24
        int left = ways(grid, i, j - 1, memo); // @25
        memo[i][j] = up + left; // @26
        return memo[i][j]; // @27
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
