class Solution {
public:
    int countCornerRectangles(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        int total = 0; // @8
        for (int a = 0; a < m; ++a) { // @9
            for (int b = a + 1; b < m; ++b) { // @10
                int both = 0; // @11
                for (int c = 0; c < n; ++c) { // @12
                    if (grid[a][c] == 1 && grid[b][c] == 1) { // @13
                        both += 1; // @14
                    }
                }
                total += both * (both - 1) / 2; // @17
            }
        }
        return total; // @20
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 7 && a[0].size() <= 7, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
return s.countCornerRectangles(a);
