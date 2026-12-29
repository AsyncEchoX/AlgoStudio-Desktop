class Solution {
public:
    int rob(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        if (n == 1) { // @7
            return nums[0]; // @8
        }
        vector<vector<int>> dp = vector<vector<int>>(n + 2, vector<int>(2)); // @10
        for (int i = 0; i < n; ++i) { // @11
            dp[i + 2][0] = dp[i + 1][0]; // @12
            dp[i + 2][1] = dp[i + 1][1]; // @13
            if (i > 0) { // @14
                dp[i + 2][0] = std::max(dp[i + 2][0], dp[i][0] + nums[i]); // @15
            }
            if (i < n - 1) { // @17
                dp[i + 2][1] = std::max(dp[i + 2][1], dp[i][1] + nums[i]); // @18
            }
        }
        return std::max(dp[n + 1][0], dp[n + 1][1]); // @21
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 60, "nums 长度应在 0 到 60 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 10000000, "nums 每个值应在 0 至 10000000 之间。"s);
}
return s.rob(nums);
