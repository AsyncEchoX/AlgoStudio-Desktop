class Solution {
public:
    int maxDistance(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<vector<int>> dist(m, vector<int>(n)); // @8
        vector<int> delta = {-1, 0, 1, 0, -1}; // @9
        deque<int> q; // @10
        for (int r = 0; r < m; ++r) { // @11
            for (int c = 0; c < n; ++c) { // @12
                if (grid[r][c] == 1) { // @13
                    dist[r][c] = 0; // @14
                    q.push_back(r * n + c); // @15
                }
                else { // @17
                    dist[r][c] = m + n; // @18
                }
            }
        }
        while (!q.empty()) { // @22
            int id = q.front(); q.pop_front(); // @23
            int r = id / n; // @24
            int c = id % n; // @25
            for (int d = 0; d < 4; ++d) { // @26
                int u = r + delta[d]; // @27
                int v = c + delta[d + 1]; // @28
                if (u >= 0 && u < m && v >= 0 && v < n) { // @29
                    if (dist[u][v] == m + n) { // @30
                        dist[u][v] = dist[r][c] + 1; // @31
                        q.push_back(u * n + v); // @32
                    }
                }
            }
        }
        int best = -1; // @37
        for (int r = 0; r < m; ++r) { // @38
            for (int c = 0; c < n; ++c) { // @39
                if (grid[r][c] == 0 && dist[r][c] < m + n) { // @40
                    best = max(best, dist[r][c]); // @41
                }
            }
        }
        return best; // @45
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 6 && a[0].size() <= 6 && a.size() == a[0].size(), "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
return s.maxDistance(a);
