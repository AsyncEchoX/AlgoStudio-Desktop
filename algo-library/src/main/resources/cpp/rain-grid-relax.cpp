class Solution {
public:
    int trapRainWater(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<vector<int>> level = vector<vector<int>>(m, vector<int>(n)); // @8
        for (int i = 0; i < m; ++i) { // @9
            for (int j = 0; j < n; ++j) { // @10
                level[i][j] = grid[i][j]; // @11
                if (i > 0 && i < m - 1 && j > 0 && j < n - 1) { // @12
                    level[i][j] = 20000; // @13
                }
            }
        }
        bool changed = true; // @17
        while (changed) { // @18
            changed = false; // @19
            for (int i = 1; i < m - 1; ++i) { // @20
                for (int j = 1; j < n - 1; ++j) { // @21
                    int a = std::min(level[i - 1][j], level[i + 1][j]); // @22
                    int b = std::min(level[i][j - 1], level[i][j + 1]); // @23
                    int limit = std::max(grid[i][j], std::min(a, b)); // @24
                    if (limit < level[i][j]) { // @25
                        level[i][j] = limit; // @26
                        changed = true; // @27
                    }
                }
            }
        }
        int water = 0; // @32
        for (int i = 0; i < m; ++i) { // @33
            for (int j = 0; j < n; ++j) { // @34
                water += level[i][j] - grid[i][j]; // @35
            }
        }
        return water; // @38
    }
};
%%
auto grid = in.grid();
in.check(1 <= int(grid.size()) && int(grid.size()) <= 7, "矩阵行数超出范围。"s);
for (const auto& rowCheck : grid) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 7, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(0 <= cell && cell <= 20000, "请检查矩阵中的值。"s);
    }
}
return s.trapRainWater(grid);
