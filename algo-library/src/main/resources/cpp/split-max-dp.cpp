class Solution {
public:
    int splitArray(vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        vector<int> prefix = vector<int>(n + 1); // @7
        for (int i = 0; i < n; ++i) { // @8
            prefix[i + 1] = prefix[i] + nums[i]; // @9
        }
        vector<vector<int>> dp = vector<vector<int>>(k + 1, vector<int>(n + 1)); // @11
        for (int i = 0; i < k + 1; ++i) { // @12
            fill(dp[i].begin(), dp[i].end(), prefix[n] + 1); // @13
        }
        dp[0][0] = 0; // @15
        for (int part = 1; part < k + 1; ++part) { // @16
            for (int end = part; end < n + 1; ++end) { // @17
                for (int pos = part - 1; pos < end; ++pos) { // @18
                    int cost = std::max(dp[part - 1][pos], prefix[end] - prefix[pos]); // @19
                    dp[part][end] = std::min(dp[part][end], cost); // @20
                }
            }
        }
        return dp[k][n]; // @24
    }
};
%%
auto nums = in.ints();
auto k = in.num();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 20, "nums 长度应在 1 到 20 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 1000000, "nums 每个值应在 0 至 1000000 之间。"s);
}
in.check(1 <= k && k <= int(nums.size()), "段数要在 1 到数组长度之间。"s);
return s.splitArray(nums, k);
