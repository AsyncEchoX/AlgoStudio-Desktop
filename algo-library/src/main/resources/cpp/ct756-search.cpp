class Solution {
public:
    int countServers(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        int total = 0; // @8
        for (int r = 0; r < m; ++r) { // @9
            for (int c = 0; c < n; ++c) { // @10
                if (grid[r][c] == 1) { // @11
                    bool found = false; // @12
                    for (int j = 0; j < n; ++j) { // @13
                        if (j != c && grid[r][j] == 1) { // @14
                            found = true; // @15
                        }
                    }
                    for (int i = 0; i < m; ++i) { // @18
                        if (i != r && grid[i][c] == 1) { // @19
                            found = true; // @20
                        }
                    }
                    if (found) { // @23
                        total += 1; // @24
                    }
                }
            }
        }
        return total; // @29
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 7 && a[0].size() <= 7, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
return s.countServers(a);
