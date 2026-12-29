class Solution {
public:
    int sumSubarrayMins(vector<int>& nums) { // @5
        vector<int> stack = vector<int>(); // @6
        vector<long long> dp = vector<long long>(int(nums.size())); // @7
        long long total = static_cast<long long>(0); // @8
        for (int i = 0; i < int(nums.size()); ++i) { // @9
            while (int(stack.size()) > 0 && nums[stack.back()] >= nums[i]) { // @10
                stack.pop_back(); // @11
            }
            int prev = int(stack.size()) > 0 ? stack.back() : -1; // @13
            dp[i] = static_cast<long long>(nums[i]) * (i - prev); // @14
            if (prev >= 0) { // @15
                dp[i] += dp[prev]; // @16
            }
            stack.push_back(i); // @18
            total = (total + dp[i]) % 1000000007; // @19
        }
        return static_cast<int>(total); // @21
    }
};
%%
auto nums = in.ints();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 56, "nums 长度应在 1 到 56 之间。"s);
for (int item : nums) {
    in.check(1 <= item && item <= 1000000000, "nums 每个值应在 1 至 1000000000 之间。"s);
}
return s.sumSubarrayMins(nums);
