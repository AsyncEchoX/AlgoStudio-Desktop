class Solution {
public:
    int jump(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        if (n == 0) { // @7
            return -1; // @8
        }
        vector<int> dp = vector<int>(n); // @10
        fill(dp.begin(), dp.end(), n); // @11
        dp[0] = 0; // @12
        for (int i = 0; i < n; ++i) { // @13
            if (dp[i] == n) { // @14
                continue; // @15
            }
            int last = i + std::min(nums[i], n - 1 - i); // @17
            for (int j = i + 1; j < last + 1; ++j) { // @18
                dp[j] = std::min(dp[j], dp[i] + 1); // @19
            }
        }
        return dp[n - 1] == n ? -1 : dp[n - 1]; // @22
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 128, "nums 长度应在 0 到 128 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 1000000000, "nums 每个值应在 0 至 1000000000 之间。"s);
}
return s.jump(nums);
