class Solution {
public:
    vector<vector<int>> pathWithObstacles(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<vector<bool>> dp = vector<vector<bool>>(m, vector<bool>(n)); // @8
        for (int i = m - 1; i > -1; --i) { // @9
            for (int j = n - 1; j > -1; --j) { // @10
                if (grid[i][j] == 1) { // @11
                    continue; // @12
                }
                bool down = i + 1 < m && bool(dp[i + 1][j]); // @14
                bool right = j + 1 < n && bool(dp[i][j + 1]); // @15
                dp[i][j] = i == m - 1 && j == n - 1 || down || right; // @16
            }
        }
        vector<vector<int>> path = vector<vector<int>>(); // @19
        if (!bool(dp[0][0])) { // @20
            return path; // @21
        }
        int row = 0; // @23
        int col = 0; // @24
        path.push_back(vector<int>{row, col}); // @25
        while (row < m - 1 || col < n - 1) { // @26
            if (row + 1 < m && bool(dp[row + 1][col])) { // @27
                row += 1; // @28
            } else { // @29
                col += 1; // @30
            }
            path.push_back(vector<int>{row, col}); // @32
        }
        return path; // @34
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
