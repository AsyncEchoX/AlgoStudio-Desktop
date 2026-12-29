class Solution {
public:
    int findNumberOfLIS(vector<int>& nums) { // @5
        vector<int> dp = vector<int>(int(nums.size())); // @6
        vector<int> ways = vector<int>(int(nums.size())); // @7
        int best = 0; // @8
        for (int i = 0; i < int(nums.size()); ++i) { // @9
            dp[i] = 1; // @10
            ways[i] = 1; // @11
            for (int j = 0; j < i; ++j) { // @12
                if (nums[j] >= nums[i]) { // @13
                    continue; // @14
                }
                if (dp[j] + 1 > dp[i]) { // @16
                    dp[i] = dp[j] + 1; // @17
                    ways[i] = ways[j]; // @18
                } else { // @19
                    if (dp[j] + 1 == dp[i]) { // @20
                        ways[i] += ways[j]; // @21
                    }
                }
            }
            best = std::max(best, dp[i]); // @25
        }
        int ans = 0; // @27
        for (int i = 0; i < int(nums.size()); ++i) { // @28
            if (dp[i] == best) { // @29
                ans += ways[i]; // @30
            }
        }
        return ans; // @33
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 32, "nums 长度应在 0 到 32 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
return s.findNumberOfLIS(nums);
