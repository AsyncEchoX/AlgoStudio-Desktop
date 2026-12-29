class Solution {
public:
    int countServers(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        int total = 0; // @8
        vector<int> row(m); // @9
        vector<int> col(n); // @10
        for (int r = 0; r < m; ++r) { // @11
            for (int c = 0; c < n; ++c) { // @12
                row[r] += grid[r][c]; // @13
                col[c] += grid[r][c]; // @14
            }
        }
        for (int r = 0; r < m; ++r) { // @17
            for (int c = 0; c < n; ++c) { // @18
                if (grid[r][c] == 1) { // @19
                    if (row[r] > 1 || col[c] > 1) { // @20
                        total += 1; // @21
                    }
                }
            }
        }
        return total; // @26
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 7 && a[0].size() <= 7, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
return s.countServers(a);
