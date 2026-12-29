class Solution {
public:
    int numDistinctIslands(vector<vector<int>>& grid) { // @5
        unordered_set<string> shapes = unordered_set<string>(); // @6
        vector<int> dirs = vector<int>{1, 0, -1, 0, 1}; // @7
        for (int r = 0; r < int(grid.size()); ++r) { // @8
            for (int c = 0; c < int(grid[0].size()); ++c) { // @9
                if (grid[r][c] == 1) { // @10
                    string code = string(); // @11
                    explore(grid, r, c, dirs, code); // @12
                    shapes.insert(code); // @13
                }
            }
        }
        return int(shapes.size()); // @17
    }

    void explore(vector<vector<int>>& grid, int r, int c, vector<int>& dirs, string& code) { // @20
        grid[r][c] = 0; // @21
        for (int d = 0; d < 4; ++d) { // @22
            int x = r + dirs[d]; // @23
            int y = c + dirs[d + 1]; // @24
            if ((0 <= x && x < int(grid.size())) && (0 <= y && y < int(grid[0].size())) && grid[x][y] == 1) { // @25
                code.push_back(char(static_cast<int>('0') + d)); // @26
                explore(grid, x, y, dirs, code); // @27
            }
        }
        code.push_back('B'); // @30
        return; // @31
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
return s.numDistinctIslands(grid);
