class Solution {
public:
    int closedIsland(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<int> dirs = vector<int>{1, 0, -1, 0, 1}; // @8
        for (int r = 0; r < m; ++r) { // @9
            for (int c = 0; c < n; ++c) { // @10
                bool boundary = r == 0 || c == 0 || r == m - 1 || c == n - 1; // @11
                if (boundary && grid[r][c] == 0) { // @12
                    flood(grid, r, c, dirs); // @13
                }
            }
        }
        int count = 0; // @17
        for (int r = 1; r < m - 1; ++r) { // @18
            for (int c = 1; c < n - 1; ++c) { // @19
                if (grid[r][c] == 0) { // @20
                    count += 1; // @21
                    flood(grid, r, c, dirs); // @22
                }
            }
        }
        return count; // @26
    }

    void flood(vector<vector<int>>& grid, int r, int c, vector<int>& dirs) { // @29
        grid[r][c] = 1; // @30
        for (int d = 0; d < 4; ++d) { // @31
            int x = r + dirs[d]; // @32
            int y = c + dirs[d + 1]; // @33
            if ((0 <= x && x < int(grid.size())) && (0 <= y && y < int(grid[0].size())) && grid[x][y] == 0) { // @34
                flood(grid, x, y, dirs); // @35
            }
        }
        return; // @38
    }
};
%%
auto grid = in.grid();
in.check(1 <= int(grid.size()) && int(grid.size()) <= 7, "矩阵行数超出范围。"s);
for (const auto& rowCheck : grid) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 7, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(0 <= cell && cell <= 1, "请检查矩阵中的值。"s);
    }
}
return s.closedIsland(grid);
