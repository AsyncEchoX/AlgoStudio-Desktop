class Solution {
public:
    vector<vector<int>> transpose(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<vector<int>> out(n, vector<int>(m)); // @8
        for (int r = 0; r < m; ++r) { // @9
            for (int c = 0; c < n; ++c) { // @10
                out[c][r] = grid[r][c]; // @11
            }
        }
        return out; // @14
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 8 && a[0].size() <= 8, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, -2147483648, 2147483647);
return s.transpose(a);
