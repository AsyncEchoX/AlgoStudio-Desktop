class Solution {
public:
    int maxIncreaseKeepingSkyline(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<int> row(m); // @8
        vector<int> col(n); // @9
        for (int r = 0; r < m; ++r) { // @10
            for (int c = 0; c < n; ++c) { // @11
                row[r] = max(row[r], grid[r][c]); // @12
                col[c] = max(col[c], grid[r][c]); // @13
            }
        }
        int total = 0; // @16
        for (int r = 0; r < m; ++r) { // @17
            for (int c = 0; c < n; ++c) { // @18
                int cap = min(row[r], col[c]); // @19
                total += cap - grid[r][c]; // @20
            }
        }
        return total; // @23
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 8 && a[0].size() <= 8 && a.size() == a[0].size(), "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 100);
return s.maxIncreaseKeepingSkyline(a);
