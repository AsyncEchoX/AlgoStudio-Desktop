class Solution {
public:
    int longestArithSeqLength(vector<int>& nums) { // @5
        vector<unordered_map<long long, int>> dp = vector<unordered_map<long long, int>>(); // @6
        int best = std::min(1, int(nums.size())); // @7
        for (int right = 0; right < int(nums.size()); ++right) { // @8
            dp.push_back(unordered_map<long long, int>()); // @9
            for (int left = 0; left < right; ++left) { // @10
                long long diff = static_cast<long long>(nums[right]) - nums[left]; // @11
                int size = (dp[left].contains(diff) ? dp[left].at(diff) : 1) + 1; // @12
                dp[right][diff] = std::max((dp[right].contains(diff) ? dp[right].at(diff) : 0), size); // @13
                best = std::max(best, size); // @14
            }
        }
        return best; // @17
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 17, "nums 长度应在 0 到 17 之间。"s);
for (int item : nums) {
    in.check(-2147483648LL <= item && item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。"s);
}
return s.longestArithSeqLength(nums);
