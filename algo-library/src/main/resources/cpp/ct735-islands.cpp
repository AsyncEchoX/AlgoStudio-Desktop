class Solution {
public:
    int numEnclaves(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<int> delta = {-1, 0, 1, 0, -1}; // @8
        int total = 0; // @9
        deque<int> stack; // @10
        for (int i = 0; i < m; ++i) { // @11
            for (int j = 0; j < n; ++j) { // @12
                if (grid[i][j] == 1) { // @13
                    int size = 0; // @14
                    bool edge = false; // @15
                    grid[i][j] = 0; // @16
                    stack.push_back(i * n + j); // @17
                    while (!stack.empty()) { // @18
                        int id = stack.back(); stack.pop_back(); // @19
                        size += 1; // @20
                        int r = id / n; // @21
                        int c = id % n; // @22
                        if (r == 0 || c == 0 || r == m - 1 || c == n - 1) { // @23
                            edge = true; // @24
                        }
                        for (int d = 0; d < 4; ++d) { // @26
                            int u = r + delta[d]; // @27
                            int v = c + delta[d + 1]; // @28
                            if (u >= 0 && u < m && v >= 0 && v < n) { // @29
                                if (grid[u][v] == 1) { // @30
                                    grid[u][v] = 0; // @31
                                    stack.push_back(u * n + v); // @32
                                }
                            }
                        }
                    }
                    if (edge == false) { // @37
                        total += size; // @38
                    }
                }
            }
        }
        return total; // @43
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 6 && a[0].size() <= 6, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
return s.numEnclaves(a);
