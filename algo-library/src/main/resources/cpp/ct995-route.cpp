class Solution {
public:
    int cherryPickup(const vector<vector<int>>& grid) { // @5
        int n = int(grid.size()); // @6
        int steps = 2 * n - 2; // @7
        int best = 0; // @8
        int size = 1 << steps; // @9
        for (int mask = 0; mask < size; ++mask) { // @10
            int down = __builtin_popcount(mask); // @11
            if (down == n - 1) { // @12
                vector<vector<int>> used(n, vector<int>(n)); // @13
                int r = 0; // @14
                int c = 0; // @15
                int first = grid[0][0]; // @16
                used[0][0] = 1; // @17
                bool ok = true; // @18
                for (int i = 0; i < steps; ++i) { // @19
                    if ((mask & (1 << i)) != 0) { // @20
                        ++r; // @21
                    } else { // @22
                        ++c; // @23
                    }
                    if (grid[r][c] == -1) { // @25
                        ok = false; // @26
                    }
                    first += grid[r][c]; // @28
                    used[r][c] = 1; // @29
                }
                if (ok) { // @31
                    vector<vector<int>> dp(n, vector<int>(n)); // @32
                    for (int i = 0; i < n; ++i) { // @33
                        for (int j = 0; j < n; ++j) { // @34
                            int prev = -1; // @35
                            if (i + j == 0) { // @36
                                prev = 0; // @37
                            }
                            if (i > 0) { // @39
                                prev = max(prev, dp[i - 1][j]); // @40
                            }
                            if (j > 0) { // @42
                                prev = max(prev, dp[i][j - 1]); // @43
                            }
                            dp[i][j] = -1; // @45
                            if (prev >= 0 && grid[i][j] >= 0) { // @46
                                dp[i][j] = prev + grid[i][j] * (1 - used[i][j]); // @47
                            }
                        }
                    }
                    best = max(best, first + dp[n - 1][n - 1]); // @51
                }
            }
        }
        return best; // @55
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,6);
in.range(int(a[0].size()),1,6);
for(const auto& row:a) for(int v:row) in.range(v,-1,1);
in.check(a.size()==a[0].size() && a[0][0]>=0 && a.back().back()>=0,"要求方阵且起终点无障碍。"); return s.cherryPickup(a);
