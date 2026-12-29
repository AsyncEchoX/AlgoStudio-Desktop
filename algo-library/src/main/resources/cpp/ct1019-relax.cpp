class Solution {
public:
    int minCost(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        int size = m * n; // @8
        vector<int> dr = {0, 0, 1, -1}; // @9
        vector<int> dc = {1, -1, 0, 0}; // @10
        vector<int> dist(size); // @11
        for (int i = 1; i < size; ++i) { // @12
            dist[i] = size; // @13
        }
        for (int round = 1; round < size; ++round) { // @15
            bool changed = false; // @16
            for (int pos = 0; pos < size; ++pos) { // @17
                int r = pos / n; // @18
                int c = pos % n; // @19
                for (int d = 0; d < 4; ++d) { // @20
                    int u = r + dr[d]; // @21
                    int v = c + dc[d]; // @22
                    if (u >= 0 && u < m && v >= 0 && v < n) { // @23
                        int to = u * n + v; // @24
                        int w = grid[r][c] == d + 1 ? 0 : 1; // @25
                        if (dist[pos] + w < dist[to]) { // @26
                            dist[to] = dist[pos] + w; // @27
                            changed = true; // @28
                        }
                    }
                }
            }
            if (!changed) { // @33
                break; // @34
            }
        }
        return dist[size - 1]; // @37
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 5 && a[0].size() <= 5, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 1, 4);
return s.minCost(a);
