class Solution {
public:
    int maxValue(const vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<int> dp(n + 1); // @8
        for (int i = 0; i < m; ++i) { // @9
            for (int j = 1; j <= n; ++j) { // @10
                int before = max(dp[j - 1], dp[j]); // @11
                dp[j] = before + grid[i][j - 1]; // @12
            }
        }
        return dp[n]; // @15
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,6);
in.range(int(a[0].size()),1,6);
for(const auto& row:a) for(int v:row) in.range(v,1,1000);
return s.maxValue(a);
