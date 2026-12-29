class Solution {
public:
    int longestIncreasingPath(vector<vector<int>>& grid) { // @5
        vector<vector<int>> memo = vector<vector<int>>(int(grid.size()), vector<int>(int(grid[0].size()))); // @6
        int best = 0; // @7
        for (int i = 0; i < int(grid.size()); ++i) { // @8
            for (int j = 0; j < int(grid[0].size()); ++j) { // @9
                int length = search(grid, i, j, memo); // @10
                best = std::max(best, length); // @11
            }
        }
        return best; // @14
    }

    int search(vector<vector<int>>& grid, int i, int j, vector<vector<int>>& memo) { // @17
        if (memo[i][j] > 0) { // @18
            return memo[i][j]; // @19
        }
        vector<int> delta = vector<int>{-1, 0, 1, 0, -1}; // @21
        int best = 1; // @22
        for (int k = 0; k < 4; ++k) { // @23
            int r = i + delta[k]; // @24
            int c = j + delta[k + 1]; // @25
            if ((0 <= r && r < int(grid.size())) && (0 <= c && c < int(grid[0].size())) && grid[r][c] > grid[i][j]) { // @26
                int length = search(grid, r, c, memo); // @27
                best = std::max(best, 1 + length); // @28
            }
        }
        memo[i][j] = best; // @31
        return best; // @32
    }
};
%%
auto grid = in.grid();
in.check(1 <= int(grid.size()) && int(grid.size()) <= 7, "矩阵行数超出范围。"s);
for (const auto& rowCheck : grid) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 7, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(-1000 <= cell && cell <= 1000, "请检查矩阵中的值。"s);
    }
}
return s.longestIncreasingPath(grid);
