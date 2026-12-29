class Solution {
public:
    int minCostII(const vector<vector<int>>& costs) { // @5
        int n = int(costs.size()); // @6
        int k = int(costs[0].size()); // @7
        vector<vector<int>> dp(n, vector<int>(k)); // @8
        for (int j = 0; j < k; ++j) { // @9
            dp[0][j] = costs[0][j]; // @10
        }
        for (int i = 1; i < n; ++i) { // @12
            for (int j = 0; j < k; ++j) { // @13
                int low = 1000000; // @14
                for (int prev = 0; prev < k; ++prev) { // @15
                    if (prev != j) { // @16
                        low = min(low, dp[i - 1][prev]); // @17
                    }
                }
                dp[i][j] = low + costs[i][j]; // @20
            }
        }
        int best = dp[n - 1][0]; // @23
        for (int j = 1; j < k; ++j) { // @24
            best = min(best, dp[n - 1][j]); // @25
        }
        return best; // @27
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,16);
in.range(int(a[0].size()),1,12);
for(const auto& row:a) for(int v:row) in.range(v,1,1000);
in.check(a.size()==1||a[0].size()>=2,"多栋房屋至少需要两种颜色。");
return s.minCostII(a);
