class Solution {
public:
    vector<int> getMaxMatrix(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<vector<int>> prefix = vector<vector<int>>(m + 1, vector<int>(n + 1)); // @8
        for (int i = 0; i < m; ++i) { // @9
            for (int j = 0; j < n; ++j) { // @10
                prefix[i + 1][j + 1] = grid[i][j] + prefix[i][j + 1] + prefix[i + 1][j] - prefix[i][j]; // @11
            }
        }
        int best = grid[0][0]; // @14
        vector<int> ans = vector<int>{0, 0, 0, 0}; // @15
        for (int top = 0; top < m; ++top) { // @16
            for (int left = 0; left < n; ++left) { // @17
                for (int bottom = top; bottom < m; ++bottom) { // @18
                    for (int right = left; right < n; ++right) { // @19
                        int total = prefix[bottom + 1][right + 1] - prefix[top][right + 1] - prefix[bottom + 1][left] + prefix[top][left]; // @20
                        if (total > best) { // @21
                            best = total; // @22
                            ans = vector<int>{top, left, bottom, right}; // @23
                        }
                    }
                }
            }
        }
        return ans; // @29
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
return s.getMaxMatrix(grid);
