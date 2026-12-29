class Solution {
public:
    int findTargetSumWays(vector<int>& nums, int target) { // @5
        int total = 0; // @6
        for (int x : nums) { // @7
            total += x; // @8
        }
        int diff = total - std::abs(target); // @10
        if (diff < 0 || diff % 2 != 0) { // @11
            return 0; // @12
        }
        int capacity = diff / 2; // @14
        vector<int> dp = vector<int>(capacity + 1); // @15
        dp[0] = 1; // @16
        for (int x : nums) { // @17
            for (int j = capacity; j > x - 1; --j) { // @18
                dp[j] += dp[j - x]; // @19
            }
        }
        return dp[capacity]; // @22
    }
};
%%
auto nums = in.ints();
auto target = in.num();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 15, "nums 长度应在 0 到 15 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 40, "nums 每个值应在 0 至 40 之间。"s);
}
in.check(-10000 <= target && target <= 10000, "target 取值为 -10000 至 10000。"s);
int sumIn = 0;
for (int vIn : nums) {
    sumIn += vIn;
}
in.check(sumIn <= 96, "数组元素之和不能超过 96。"s);
return s.findTargetSumWays(nums, target);
