class Solution {
public:
    int countCornerRectangles(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        int total = 0; // @8
        vector<vector<int>> seen(n, vector<int>(n)); // @9
        for (int r = 0; r < m; ++r) { // @10
            for (int a = 0; a < n; ++a) { // @11
                for (int b = a + 1; b < n; ++b) { // @12
                    if (grid[r][a] == 1 && grid[r][b] == 1) { // @13
                        total += seen[a][b]; // @14
                        seen[a][b] += 1; // @15
                    }
                }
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
