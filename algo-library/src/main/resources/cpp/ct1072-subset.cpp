class Solution {
public:
    int minimumEffort(const vector<vector<int>>& tasks) { // @5
        int n = int(tasks.size()); // @6
        int size = 1 << n; // @7
        vector<int> dp(size); // @8
        for (int mask = 1; mask < size; ++mask) { // @9
            dp[mask] = 1000000; // @10
            for (int i = 0; i < n; ++i) { // @11
                if ((mask & (1 << i)) != 0) { // @12
                    int rest = mask ^ (1 << i); // @13
                    int reserve = tasks[i][0] + dp[rest]; // @14
                    int cost = max(tasks[i][1], reserve); // @15
                    dp[mask] = min(dp[mask], cost); // @16
                }
            }
        }
        return dp[size - 1]; // @20
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,10);
in.range(int(a[0].size()),2,2);
for(const auto& row:a) for(int v:row) in.range(v,1,10000);
for(auto& row:a) in.check(row[0]<=row[1],"消耗不能超过门槛。"); return s.minimumEffort(a);
