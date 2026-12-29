class Solution {
public:
    int maxDistance(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<vector<int>> dist(m, vector<int>(n)); // @8
        for (int r = 0; r < m; ++r) { // @9
            for (int c = 0; c < n; ++c) { // @10
                if (grid[r][c] == 1) { // @11
                    dist[r][c] = 0; // @12
                }
                else { // @14
                    dist[r][c] = m + n; // @15
                }
            }
        }
        for (int r = 0; r < m; ++r) { // @19
            for (int c = 0; c < n; ++c) { // @20
                if (r > 0) { // @21
                    dist[r][c] = min(dist[r][c], dist[r-1][c] + 1); // @22
                }
                if (c > 0) { // @24
                    dist[r][c] = min(dist[r][c], dist[r][c-1] + 1); // @25
                }
            }
        }
        for (int r = m - 1; r >= 0; --r) { // @29
            for (int c = n - 1; c >= 0; --c) { // @30
                if (r + 1 < m) { // @31
                    dist[r][c] = min(dist[r][c], dist[r+1][c] + 1); // @32
                }
                if (c + 1 < n) { // @34
                    dist[r][c] = min(dist[r][c], dist[r][c+1] + 1); // @35
                }
            }
        }
        int best = -1; // @39
        for (int r = 0; r < m; ++r) { // @40
            for (int c = 0; c < n; ++c) { // @41
                if (grid[r][c] == 0 && dist[r][c] < m + n) { // @42
                    best = max(best, dist[r][c]); // @43
                }
            }
        }
        return best; // @47
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 6 && a[0].size() <= 6 && a.size() == a[0].size(), "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
return s.maxDistance(a);
