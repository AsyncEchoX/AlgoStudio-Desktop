class Solution {
public:
    bool predictTheWinner(vector<int>& nums) { // @5
        vector<int> dp = nums; // @6
        for (int i = int(nums.size()) - 2; i > -1; --i) { // @7
            for (int j = i + 1; j < int(nums.size()); ++j) { // @8
                int takeLeft = nums[i] - dp[j]; // @9
                int takeRight = nums[j] - dp[j - 1]; // @10
                dp[j] = std::max(takeLeft, takeRight); // @11
            }
        }
        return dp[int(nums.size()) - 1] >= 0; // @14
    }
};
%%
auto nums = in.ints();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 20, "nums 长度应在 1 到 20 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 10000000, "nums 每个值应在 0 至 10000000 之间。"s);
}
return s.predictTheWinner(nums);
