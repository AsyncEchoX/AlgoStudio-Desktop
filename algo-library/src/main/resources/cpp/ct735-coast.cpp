class Solution {
public:
    int numEnclaves(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<int> delta = {-1, 0, 1, 0, -1}; // @8
        int total = 0; // @9
        deque<int> q; // @10
        for (int i = 0; i < m; ++i) { // @11
            for (int j = 0; j < n; ++j) { // @12
                if (grid[i][j] == 1) { // @13
                    total += 1; // @14
                    if (i == 0 || j == 0 || i == m - 1 || j == n - 1) { // @15
                        grid[i][j] = 0; // @16
                        q.push_back(i * n + j); // @17
                    }
                }
            }
        }
        while (!q.empty()) { // @22
            int id = q.front(); q.pop_front(); // @23
            total -= 1; // @24
            int r = id / n; // @25
            int c = id % n; // @26
            for (int d = 0; d < 4; ++d) { // @27
                int u = r + delta[d]; // @28
                int v = c + delta[d + 1]; // @29
                if (u >= 0 && u < m && v >= 0 && v < n) { // @30
                    if (grid[u][v] == 1) { // @31
                        grid[u][v] = 0; // @32
                        q.push_back(u * n + v); // @33
                    }
                }
            }
        }
        return total; // @38
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 6 && a[0].size() <= 6, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
return s.numEnclaves(a);
