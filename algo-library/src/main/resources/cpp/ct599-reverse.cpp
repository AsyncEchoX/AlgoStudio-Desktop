class Solution {
public:
    vector<vector<int>> pacificAtlantic(vector<vector<int>>& heights) { // @5
        int m = int(heights.size()); // @6
        int n = int(heights[0].size()); // @7
        vector<int> delta = {-1, 0, 1, 0, -1}; // @8
        vector<vector<int>> out; // @9
        vector<vector<int>> reach(m, vector<int>(n)); // @10
        for (int k = 0; k < 2; ++k) { // @11
            int bit = 1 << k; // @12
            deque<int> q; // @13
            for (int i = 0; i < m; ++i) { // @14
                for (int j = 0; j < n; ++j) { // @15
                    if ((k == 0 && (i == 0 || j == 0)) || (k == 1 && (i == m-1 || j == n-1))) { // @16
                        reach[i][j] |= bit; // @17
                        q.push_back(i * n + j); // @18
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
                        if ((reach[u][v] & bit) == 0 && heights[u][v] >= heights[r][c]) { // @30
                            reach[u][v] |= bit; // @31
                            q.push_back(u * n + v); // @32
                        }
                    }
                }
            }
        }
        for (int i = 0; i < m; ++i) { // @38
            for (int j = 0; j < n; ++j) { // @39
                if (reach[i][j] == 3) { // @40
                    out.push_back({i, j}); // @41
                }
            }
        }
        return out; // @45
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 4 && a[0].size() <= 4, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 100);
return s.pacificAtlantic(a);
