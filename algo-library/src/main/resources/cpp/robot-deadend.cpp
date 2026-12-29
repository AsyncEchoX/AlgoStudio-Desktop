class Solution {
public:
    vector<vector<int>> pathWithObstacles(vector<vector<int>>& grid) { // @5
        vector<vector<bool>> blocked = vector<vector<bool>>(int(grid.size()), vector<bool>(int(grid[0].size()))); // @6
        vector<vector<int>> path = vector<vector<int>>(); // @7
        bool ok = walk(grid, 0, 0, blocked, path); // @8
        return path; // @9
    }

    bool walk(vector<vector<int>>& grid, int row, int col, vector<vector<bool>>& blocked, vector<vector<int>>& path) { // @12
        if (row == int(grid.size()) || col == int(grid[0].size()) || grid[row][col] == 1 || bool(blocked[row][col])) { // @13
            return false; // @14
        }
        path.push_back(vector<int>{row, col}); // @16
        if (row == int(grid.size()) - 1 && col == int(grid[0].size()) - 1) { // @17
            return true; // @18
        }
        bool down = walk(grid, row + 1, col, blocked, path); // @20
        if (down) { // @21
            return true; // @22
        }
        bool right = walk(grid, row, col + 1, blocked, path); // @24
        if (right) { // @25
            return true; // @26
        }
        path.pop_back(); // @28
        blocked[row][col] = true; // @29
        return false; // @30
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
return s.pathWithObstacles(grid);
