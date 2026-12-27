class Solution {
public:
    int minCostClimbingStairs(const vector<int>& cost) { // @5
        int n = int(cost.size()); // @6
        vector<int> dp(n + 1, 0); // @7 下标 n 代表楼顶，0 和存在的 1 都是可免费到达的起点
        for (int i = 2; i <= n; ++i) { // @8
            int one = dp[i - 1] + cost[i - 1]; // @9
            int two = dp[i - 2] + cost[i - 2]; // @10
            dp[i] = min(one, two); // @11
        }
        return dp[n]; // @13
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 60, "请输入 0～60 个整数");
for (int x : a) in.range(x, 0, 10000000);
return s.minCostClimbingStairs(a);
