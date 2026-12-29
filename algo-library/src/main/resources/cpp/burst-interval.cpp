class Solution {
public:
    int maxCoins(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> a = vector<int>(n + 2); // @7
        a[0] = 1; // @8
        a[n + 1] = 1; // @9
        for (int i = 0; i < n; ++i) { // @10
            a[i + 1] = nums[i]; // @11
        }
        vector<vector<int>> dp = vector<vector<int>>(n + 2, vector<int>(n + 2)); // @13
        for (int width = 2; width < n + 2; ++width) { // @14
            for (int left = 0; left < n + 2 - width; ++left) { // @15
                int right = left + width; // @16
                for (int last = left + 1; last < right; ++last) { // @17
                    int gain = a[left] * a[last] * a[right]; // @18
                    int score = dp[left][last] + gain + dp[last][right]; // @19
                    dp[left][right] = std::max(dp[left][right], score); // @20
                }
            }
        }
        return dp[0][n + 1]; // @24
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 13, "nums 长度应在 0 到 13 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 100, "nums 每个值应在 0 至 100 之间。"s);
}
return s.maxCoins(nums);
