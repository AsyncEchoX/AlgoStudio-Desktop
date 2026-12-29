class Solution {
public:
    int minCostClimbingStairs(const vector<int>& cost) { // @5
        int near = 0, far = 0; // @6
        for (int i = int(cost.size()) - 1; i >= 0; --i) { // @7
            int cur = cost[i] + min(near, far); // @8
            far = near; // @9
            near = cur; // @10
        }
        return min(near, far); // @12
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 60, "请输入 0～60 个整数");
for (int x : a) in.range(x, 0, 10000000);
return s.minCostClimbingStairs(a);
