class Solution {
public:
    vector<vector<int>> pacificAtlantic(vector<vector<int>>& heights) { // @5
        int m = int(heights.size()); // @6
        int n = int(heights[0].size()); // @7
        vector<int> delta = {-1, 0, 1, 0, -1}; // @8
        vector<vector<int>> out; // @9
        for (int i = 0; i < m; ++i) { // @10
            for (int j = 0; j < n; ++j) { // @11
                vector<vector<int>> seen(m, vector<int>(n)); // @12
                int ocean = 0; // @13
                deque<int> q; // @14
                seen[i][j] = 1; // @15
                q.push_back(i * n + j); // @16
                while (!q.empty()) { // @17
                    int id = q.front(); q.pop_front(); // @18
                    int r = id / n; // @19
                    int c = id % n; // @20
                    if (r == 0 || c == 0) { // @21
                        ocean |= 1; // @22
                    }
                    if (r == m-1 || c == n-1) { // @24
                        ocean |= 2; // @25
                    }
                    for (int d = 0; d < 4; ++d) { // @27
                        int u = r + delta[d]; // @28
                        int v = c + delta[d + 1]; // @29
                        if (u >= 0 && u < m && v >= 0 && v < n) { // @30
                            if (seen[u][v] == 0 && heights[u][v] <= heights[r][c]) { // @31
                                seen[u][v] = 1; // @32
                                q.push_back(u * n + v); // @33
                            }
                        }
                    }
                }
                if (ocean == 3) { // @38
                    out.push_back({i, j}); // @39
                }
            }
        }
        return out; // @43
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 4 && a[0].size() <= 4, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 100);
return s.pacificAtlantic(a);
