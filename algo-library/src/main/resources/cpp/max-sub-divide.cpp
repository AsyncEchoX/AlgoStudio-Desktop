class Solution {
public:
    int maxSubArray(vector<int>& nums) { // @5
        return solve(nums, 0, int(nums.size()))[3]; // @6
    }
    array<int,4> solve(vector<int>& nums, int lo, int hi) { // @8
        if (hi - lo == 1) { // @9
            int x = nums[lo]; // @10
            return {x, x, x, x}; // @11
        }
        int mid = (lo + hi) / 2; // @13
        auto a = solve(nums, lo, mid); // @14
        auto b = solve(nums, mid, hi); // @15
        int sum = a[0] + b[0]; // @16
        int prefix = max(a[1], a[0] + b[1]); // @17
        int suffix = max(b[2], a[2] + b[0]); // @18
        int best = max(max(a[3], b[3]), a[2] + b[1]); // @19
        return {sum, prefix, suffix, best}; // @20
    }
};
%%
auto a = in.ints();
in.check(!a.empty() && a.size() <= 80, "请输入 1～80 个整数");
for (int x : a) in.range(x, -10000000, 10000000);
return s.maxSubArray(a);
