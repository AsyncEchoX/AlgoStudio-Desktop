class Solution {
public:
    vector<int> hitBricks(vector<vector<int>>& grid, vector<vector<int>>& hits) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<int> delta = {-1, 0, 1, 0, -1}; // @8
        int h = int(hits.size()); // @9
        vector<int> ans(h); // @10
        for (auto& p : hits) { // @11
            grid[p[0]][p[1]] -= 1; // @12
        }
        vector<vector<int>> stable(m, vector<int>(n)); // @14
        deque<int> q; // @15
        for (int turn = 0; turn < h + 1; ++turn) { // @16
            int i = h - turn; // @17
            if (i == h) { // @18
                for (int j = 0; j < n; ++j) { // @19
                    if (grid[0][j] == 1) { // @20
                        stable[0][j] = 1; // @21
                        q.push_back(j); // @22
                    }
                }
            }
            else { // @26
                int x = hits[i][0]; // @27
                int y = hits[i][1]; // @28
                grid[x][y] += 1; // @29
                if (grid[x][y] == 1) { // @30
                    bool fixed = x == 0; // @31
                    for (int d = 0; d < 4; ++d) { // @32
                        int a = x + delta[d]; // @33
                        int b = y + delta[d + 1]; // @34
                        if (a >= 0 && a < m && b >= 0 && b < n && stable[a][b] == 1) { // @35
                            fixed = true; // @36
                        }
                    }
                    if (fixed) { // @39
                        stable[x][y] = 1; // @40
                        q.push_back(x * n + y); // @41
                    }
                }
            }
            int gain = 0; // @45
            while (!q.empty()) { // @46
                int id = q.front(); q.pop_front(); // @47
                gain += 1; // @48
                int r = id / n; // @49
                int c = id % n; // @50
                for (int d = 0; d < 4; ++d) { // @51
                    int u = r + delta[d]; // @52
                    int v = c + delta[d + 1]; // @53
                    if (u >= 0 && u < m && v >= 0 && v < n && grid[u][v] == 1 && stable[u][v] == 0) { // @54
                        stable[u][v] = 1; // @55
                        q.push_back(u * n + v); // @56
                    }
                }
            }
            if (i < h) { // @60
                ans[i] = max(0, gain - 1); // @61
            }
        }
        return ans; // @64
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=1 && int(a.size())<=5,"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,1);

auto h=in.grid();
in.check(int(h.size())>=0 && int(h.size())<=12 && (int(h.size())==0 || int(h[0].size())==2),"数据尺寸无效。");
for(auto& row:h) for(int x:row) in.range(x,0,4);

in.check(int(a[0].size()) <= 5,"砖墙列数过大。");
for(auto& p:h)in.check(p[0]<int(a.size()) && p[1]<int(a[0].size()),"敲击位置越界。");
return s.hitBricks(a,h);
