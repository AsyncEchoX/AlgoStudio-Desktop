class Solution {
public:
    int maxIncreaseKeepingSkyline(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        int total = 0; // @8
        for (int r = 0; r < m; ++r) { // @9
            for (int c = 0; c < n; ++c) { // @10
                int highRow = 0; // @11
                int highCol = 0; // @12
                for (int i = 0; i < n; ++i) { // @13
                    highRow = max(highRow, grid[r][i]); // @14
                    highCol = max(highCol, grid[i][c]); // @15
                }
                int cap = min(highRow, highCol); // @17
                total += cap - grid[r][c]; // @18
            }
        }
        return total; // @21
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 8 && a[0].size() <= 8 && a.size() == a[0].size(), "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 100);
return s.maxIncreaseKeepingSkyline(a);
