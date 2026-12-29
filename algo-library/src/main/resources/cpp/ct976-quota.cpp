class Solution {
public:
    int twoCitySchedCost(const vector<vector<int>>& costs) { // @5
        int n = int(costs.size()); // @6
        int half = n / 2; // @7
        vector<int> dp(half + 1); // @8
        for (int j = 1; j <= half; ++j) { // @9
            dp[j] = 1000000; // @10
        }
        for (int i = 0; i < n; ++i) { // @12
            for (int j = min(half, i + 1); j >= 1; --j) { // @13
                int toA = dp[j - 1] + costs[i][0]; // @14
                int toB = dp[j] + costs[i][1]; // @15
                dp[j] = min(toA, toB); // @16
            }
            dp[0] += costs[i][1]; // @18
        }
        return dp[half]; // @20
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,32);
in.range(int(a[0].size()),2,2);
for(const auto& row:a) for(int v:row) in.range(v,1,1000);
in.check(a.size()%2==0,"人数为偶数。"); return s.twoCitySchedCost(a);
