class Solution {
public:
    int orangesRotting(vector<vector<int>>& grid) { // @5
        if (int(grid.size()) == 0) { // @6
            return 0; // @7
        }
        int rows = int(grid.size()); // @9
        int cols = int(grid[0].size()); // @10
        int minute = 0; // @11
        vector<int> dr = vector<int>{1, -1, 0, 0}; // @12
        vector<int> dc = vector<int>{0, 0, 1, -1}; // @13
        while (true) { // @14
            bool changed = false; // @15
            for (int r = 0; r < rows; ++r) { // @16
                for (int c = 0; c < cols; ++c) { // @17
                    if (grid[r][c] != 2 + minute) { // @18
                        continue; // @19
                    }
                    for (int k = 0; k < 4; ++k) { // @21
                        int nr = r + dr[k]; // @22
                        int nc = c + dc[k]; // @23
                        if ((0 <= nr && nr < rows) && (0 <= nc && nc < cols) && grid[nr][nc] == 1) { // @24
                            grid[nr][nc] = 3 + minute; // @25
                            changed = true; // @26
                        }
                    }
                }
            }
            if (!changed) { // @31
                break; // @32
            }
            minute += 1; // @34
        }
        for (const auto& row : grid) { // @36
            for (int value : row) { // @37
                if (value == 1) { // @38
                    return -1; // @39
                }
            }
        }
        return minute; // @43
    }
};
%%
auto grid = in.grid();
in.check(0 <= int(grid.size()) && int(grid.size()) <= 8, "矩阵行数超出范围。"s);
for (const auto& rowCheck : grid) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 8, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(0 <= cell && cell <= 2, "请检查矩阵中的值。"s);
    }
}
return s.orangesRotting(grid);
