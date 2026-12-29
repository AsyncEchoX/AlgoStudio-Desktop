class Solution {
public:
    int findMaxLength(vector<int>& nums) { // @5
        int best = 0; // @6
        for (int left = 0; left < int(nums.size()); ++left) { // @7
            int balance = 0; // @8
            for (int right = left; right < int(nums.size()); ++right) { // @9
                balance += nums[right] == 1 ? 1 : -1; // @10
                if (balance == 0) { // @11
                    best = std::max(best, right - left + 1); // @12
                }
            }
        }
        return best; // @16
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 1, "nums 每个值应在 0 至 1 之间。"s);
}
return s.findMaxLength(nums);
