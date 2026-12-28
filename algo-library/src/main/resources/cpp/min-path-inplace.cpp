class Solution {
public:
    int minPathSum(vector<vector<int>>& a) { // @5
        int m = int(a.size()), n = int(a[0].size()); // @6
        for (int r = 0; r < m; r++) { // @7
            for (int c = 0; c < n; c++) { // @8
                int prev = 0; // @9
                if (r == 0 && c > 0) { // @10
                    prev = a[r][c - 1]; // @11
                } else if (r > 0 && c == 0) { // @12
                    prev = a[r - 1][c]; // @13
                } else if (r > 0) { // @14
                    prev = min(a[r - 1][c], a[r][c - 1]); // @15
                }
                a[r][c] += prev; // @17
            }
        }
        return a[m - 1][n - 1]; // @20
    }
};
%%
auto grid = in.grid();
in.check(!grid.empty() && !grid[0].empty() && grid.size() <= 10 && grid[0].size() <= 10, "需要 1 × 1 到 10 × 10 的非空网格");
for (const auto& row : grid) for (int x : row) in.range(x, 0, 10000000);
return s.minPathSum(grid);
