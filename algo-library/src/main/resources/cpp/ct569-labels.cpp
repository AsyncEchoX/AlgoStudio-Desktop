class Solution {
public:
    int largestIsland(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<int> delta = {-1, 0, 1, 0, -1}; // @8
        int best = 0; // @9
        vector<vector<int>> label(m, vector<int>(n)); // @10
        vector<int> area(m * n + 1); // @11
        int island = 0; // @12
        for (int i = 0; i < m; ++i) { // @13
            for (int j = 0; j < n; ++j) { // @14
                if (grid[i][j] == 1 && label[i][j] == 0) { // @15
                    island += 1; // @16
                    label[i][j] = island; // @17
                    int size = 0; // @18
                    deque<int> q; // @19
                    q.push_back(i * n + j); // @20
                    while (!q.empty()) { // @21
                        int id = q.front(); q.pop_front(); // @22
                        size += 1; // @23
                        int r = id / n; // @24
                        int c = id % n; // @25
                        for (int d = 0; d < 4; ++d) { // @26
                            int u = r + delta[d]; // @27
                            int v = c + delta[d + 1]; // @28
                            if (u >= 0 && u < m && v >= 0 && v < n) { // @29
                                if (grid[u][v] == 1 && label[u][v] == 0) { // @30
                                    label[u][v] = island; // @31
                                    q.push_back(u * n + v); // @32
                                }
                            }
                        }
                    }
                    area[island] = size; // @37
                    best = max(best, size); // @38
                }
            }
        }
        for (int r = 0; r < m; ++r) { // @42
            for (int c = 0; c < n; ++c) { // @43
                if (grid[r][c] == 0) { // @44
                    unordered_set<int> seen; // @45
                    int size = 1; // @46
                    for (int d = 0; d < 4; ++d) { // @47
                        int u = r + delta[d]; // @48
                        int v = c + delta[d + 1]; // @49
                        if (u >= 0 && u < m && v >= 0 && v < n) { // @50
                            int id = label[u][v]; // @51
                            if (id > 0 && !seen.contains(id)) { // @52
                                seen.insert(id); // @53
                                size += area[id]; // @54
                            }
                        }
                    }
                    best = max(best, size); // @58
                }
            }
        }
        return best; // @62
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 4 && a[0].size() <= 4 && a.size() == a[0].size(), "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
return s.largestIsland(a);
