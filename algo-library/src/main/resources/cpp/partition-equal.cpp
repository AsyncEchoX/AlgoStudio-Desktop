class Solution {
public:
    bool canPartition(const vector<int>& nums) { // @5
        int sum = accumulate(nums.begin(), nums.end(), 0); // @6 从 0 开始累加所有元素
        if (sum % 2 != 0) { // @7
            return false; // @8
        }
        int target = sum / 2; // @10
        vector<char> dp(target + 1, false); // @11 0 与 1 分别表示不可达和可达
        dp[0] = true; // @12
        for (int i = 0; i < int(nums.size()); ++i) { // @13
            int x = nums[i]; // @14
            for (int c = target; c >= x; --c) { // @15
                dp[c] |= dp[c - x]; // @16
            }
            if (dp[target]) { // @18
                return true; // @19
            }
        }
        return false; // @22
    }
};
%%
auto nums = in.ints();
in.check(!nums.empty() && nums.size() <= 32, "请输入 1～32 个正整数");
for (int x : nums) in.range(x, 1, 160);
in.check(accumulate(nums.begin(), nums.end(), 0) <= 160, "演示时总和不能超过 160");
return s.canPartition(nums);
