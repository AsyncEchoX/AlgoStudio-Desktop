class Solution {
public:
    int islandPerimeter(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<int> dirs = vector<int>{1, 0, -1, 0, 1}; // @8
        int total = 0; // @9
        for (int r = 0; r < m; ++r) { // @10
            for (int c = 0; c < n; ++c) { // @11
                if (grid[r][c] == 1) { // @12
                    for (int d = 0; d < 4; ++d) { // @13
                        int x = r + dirs[d]; // @14
                        int y = c + dirs[d + 1]; // @15
                        if (x < 0 || x >= m || y < 0 || y >= n || grid[x][y] == 0) { // @16
                            total += 1; // @17
                        }
                    }
                }
            }
        }
        return total; // @23
    }
};
%%
auto grid = in.grid();
in.check(1 <= int(grid.size()) && int(grid.size()) <= 8, "矩阵行数超出范围。"s);
for (const auto& rowCheck : grid) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 8, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(0 <= cell && cell <= 1, "请检查矩阵中的值。"s);
    }
}
return s.islandPerimeter(grid);
