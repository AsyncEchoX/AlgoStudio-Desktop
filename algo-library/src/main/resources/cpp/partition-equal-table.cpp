class Solution {
public:
    bool canPartition(vector<int>& nums) { // @5
        int total = 0; // @6
        for (int value : nums) { // @7
            total += value; // @8
        }
        if (total % 2 != 0) { // @10
            return false; // @11
        }
        int n = int(nums.size()); // @13
        int goal = total / 2; // @14
        vector<vector<bool>> dp = vector<vector<bool>>(n + 1, vector<bool>(goal + 1)); // @15
        dp[0][0] = true; // @16
        for (int i = 1; i < n + 1; ++i) { // @17
            int value = nums[i - 1]; // @18
            for (int j = 0; j < goal + 1; ++j) { // @19
                dp[i][j] = bool(dp[i - 1][j]); // @20
                if (j >= value) { // @21
                    dp[i][j] = bool(dp[i][j]) || bool(dp[i - 1][j - value]); // @22
                }
            }
        }
        return bool(dp[n][goal]); // @26
    }
};
%%
auto nums = in.ints();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 32, "nums 长度应在 1 到 32 之间。"s);
for (int item : nums) {
    in.check(1 <= item && item <= 160, "nums 每个值应在 1 至 160 之间。"s);
}
int cap = 0;
for (int value : nums) {
    cap += value;
}
in.check(cap <= 160, "本课总和最多 160。"s);
return s.canPartition(nums);
