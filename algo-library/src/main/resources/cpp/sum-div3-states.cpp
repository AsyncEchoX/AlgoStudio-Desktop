class Solution {
public:
    int maxSumDivThree(vector<int>& nums) { // @5
        vector<int> dp = vector<int>{0, -1, -1}; // @6
        for (int x : nums) { // @7
            vector<int> following = dp; // @8
            for (int r = 0; r < 3; ++r) { // @9
                if (dp[r] < 0) { // @10
                    continue; // @11
                }
                int value = dp[r] + x; // @13
                int pos = value % 3; // @14
                following[pos] = std::max(following[pos], value); // @15
            }
            dp = following; // @17
        }
        return dp[0]; // @19
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(1 <= item && item <= 10000, "nums 每个值应在 1 至 10000 之间。"s);
}
return s.maxSumDivThree(nums);
