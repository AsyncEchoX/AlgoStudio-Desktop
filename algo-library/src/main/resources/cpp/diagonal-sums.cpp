class Solution {
public:
    vector<int> findDiagonalOrder(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<int> ans = vector<int>(m * n); // @8
        int pos = 0; // @9
        for (int total = 0; total < m + n - 1; ++total) { // @10
            int low = std::max(0, total - n + 1); // @11
            int high = std::min(total, m - 1); // @12
            for (int k = 0; k < high - low + 1; ++k) { // @13
                int i = total % 2 == 0 ? high - k : low + k; // @14
                int j = total - i; // @15
                ans[pos] = grid[i][j]; // @16
                pos += 1; // @17
            }
        }
        return ans; // @20
    }
};
%%
auto grid = in.grid();
in.check(1 <= int(grid.size()) && int(grid.size()) <= 8, "矩阵行数超出范围。"s);
for (const auto& rowCheck : grid) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 8, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(-1000 <= cell && cell <= 1000, "请检查矩阵中的值。"s);
    }
}
return s.findDiagonalOrder(grid);
