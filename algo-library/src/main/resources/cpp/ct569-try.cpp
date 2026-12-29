class Solution {
public:
    int largestIsland(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<int> delta = {-1, 0, 1, 0, -1}; // @8
        int best = 0; // @9
        for (int i = 0; i < m; ++i) { // @10
            for (int j = 0; j < n; ++j) { // @11
                if (grid[i][j] == 0) { // @12
                    vector<vector<int>> seen(m, vector<int>(n)); // @13
                    seen[i][j] = 1; // @14
                    int size = 0; // @15
                    deque<int> q; // @16
                    q.push_back(i * n + j); // @17
                    while (!q.empty()) { // @18
                        int id = q.front(); q.pop_front(); // @19
                        size += 1; // @20
                        int r = id / n; // @21
                        int c = id % n; // @22
                        for (int d = 0; d < 4; ++d) { // @23
                            int u = r + delta[d]; // @24
                            int v = c + delta[d + 1]; // @25
                            if (u >= 0 && u < m && v >= 0 && v < n) { // @26
                                if (grid[u][v] == 1 && seen[u][v] == 0) { // @27
                                    seen[u][v] = 1; // @28
                                    q.push_back(u * n + v); // @29
                                }
                            }
                        }
                    }
                    best = max(best, size); // @34
                }
            }
        }
        return best == 0 ? m * n : best; // @38
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 4 && a[0].size() <= 4 && a.size() == a[0].size(), "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
return s.largestIsland(a);
