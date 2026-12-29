class Solution {
public:
    int longestLine(vector<vector<int>>& a) { // @5
        int m = int(a.size()); // @6
        int n = int(a[0].size()); // @7
        vector<int> dr = {0,1,1,1}; // @8
        vector<int> dc = {1,0,1,-1}; // @9
        int best = 0; // @10
        for (int d = 0; d < 4; ++d) { // @11
            vector<vector<int>> dp(m, vector<int>(n)); // @12
            for (int r = 0; r < m; ++r) { // @13
                for (int c = 0; c < n; ++c) { // @14
                    if (a[r][c] == 1) { // @15
                        int u = r - dr[d]; // @16
                        int v = c - dc[d]; // @17
                        dp[r][c] = 1; // @18
                        if (u >= 0 && u < m && v >= 0 && v < n) { // @19
                            dp[r][c] += dp[u][v]; // @20
                        }
                        best = max(best, dp[r][c]); // @22
                    }
                }
            }
        }
        return best; // @27
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 8 && a[0].size() <= 8, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
return s.longestLine(a);
