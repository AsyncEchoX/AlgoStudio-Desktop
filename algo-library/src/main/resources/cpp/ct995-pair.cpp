class Solution {
public:
    int cherryPickup(const vector<vector<int>>& grid) { // @5
        int n = int(grid.size()); // @6
        int steps = 2 * n - 2; // @7
        vector<vector<int>> dp(n, vector<int>(n)); // @8
        dp[0][0] = grid[0][0]; // @9
        for (int step = 1; step <= steps; ++step) { // @10
            vector<vector<int>> next(n, vector<int>(n)); // @11
            int lo = max(0, step - n + 1); // @12
            int hi = min(step, n - 1); // @13
            for (int a = lo; a <= hi; ++a) { // @14
                for (int b = lo; b <= hi; ++b) { // @15
                    next[a][b] = -1; // @16
                    int x = grid[a][step - a]; // @17
                    int y = grid[b][step - b]; // @18
                    if (x >= 0 && y >= 0) { // @19
                        int prev = -1; // @20
                        for (int i = max(0, a - 1); i <= min(a, step - 1); ++i) { // @21
                            for (int j = max(0, b - 1); j <= min(b, step - 1); ++j) { // @22
                                prev = max(prev, dp[i][j]); // @23
                            }
                        }
                        if (prev >= 0) { // @26
                            int gain = x; // @27
                            if (a != b) { // @28
                                gain += y; // @29
                            }
                            next[a][b] = prev + gain; // @31
                        }
                    }
                }
            }
            dp = next; // @36
        }
        return max(0, dp[n - 1][n - 1]); // @38
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,6);
in.range(int(a[0].size()),1,6);
for(const auto& row:a) for(int v:row) in.range(v,-1,1);
in.check(a.size()==a[0].size() && a[0][0]>=0 && a.back().back()>=0,"要求方阵且起终点无障碍。"); return s.cherryPickup(a);
