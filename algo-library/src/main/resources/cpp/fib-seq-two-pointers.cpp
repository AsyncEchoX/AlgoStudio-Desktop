class Solution {
public:
    int lenLongestFibSubseq(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<vector<int>> dp = vector<vector<int>>(n, vector<int>(n)); // @7
        int best = 0; // @8
        for (int end = 2; end < n; ++end) { // @9
            int left = 0; // @10
            int right = end - 1; // @11
            while (left < right) { // @12
                int total = nums[left] + nums[right]; // @13
                if (total == nums[end]) { // @14
                    int length = std::max(2, dp[left][right]) + 1; // @15
                    dp[right][end] = length; // @16
                    best = std::max(best, length); // @17
                    left += 1; // @18
                    right -= 1; // @19
                } else { // @20
                    if (total < nums[end]) { // @21
                        left += 1; // @22
                    } else { // @23
                        right -= 1; // @24
                    }
                }
            }
        }
        return best; // @29
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 20, "nums 长度应在 0 到 20 之间。"s);
for (int item : nums) {
    in.check(1 <= item && item <= 1000000000, "nums 每个值应在 1 至 1000000000 之间。"s);
}
for (int z = 1; z < int(nums.size()); ++z) {
    in.check(nums[z - 1] < nums[z], "输入需要严格递增。"s);
}
return s.lenLongestFibSubseq(nums);
