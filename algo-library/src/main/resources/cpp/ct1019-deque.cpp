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
        vector<int> done(size); // @15
        deque<int> q; // @16
        q.push_back(0); // @17
        while (!q.empty()) { // @18
            int pos = q.front(); q.pop_front(); // @19
            if (done[pos] == 0) { // @20
                done[pos] = 1; // @21
                if (pos == size - 1) { // @22
                    break; // @23
                }
                int r = pos / n; // @25
                int c = pos % n; // @26
                for (int d = 0; d < 4; ++d) { // @27
                    int u = r + dr[d]; // @28
                    int v = c + dc[d]; // @29
                    if (u >= 0 && u < m && v >= 0 && v < n) { // @30
                        int to = u * n + v; // @31
                        int w = grid[r][c] == d + 1 ? 0 : 1; // @32
                        if (dist[pos] + w < dist[to]) { // @33
                            dist[to] = dist[pos] + w; // @34
                            if (w == 0) { // @35
                                q.push_front(to); // @36
                            }
                            else { // @38
                                q.push_back(to); // @39
                            }
                        }
                    }
                }
            }
        }
        return dist[size - 1]; // @46
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 5 && a[0].size() <= 5, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 1, 4);
return s.minCost(a);
