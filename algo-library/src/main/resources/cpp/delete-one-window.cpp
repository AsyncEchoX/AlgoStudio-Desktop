class Solution {
public:
    int longestSubarray(vector<int>& nums) { // @5
        int zeros = 0; // @6
        int left = 0; // @7
        int best = 0; // @8
        for (int right = 0; right < int(nums.size()); ++right) { // @9
            if (nums[right] == 0) { // @10
                zeros += 1; // @11
            }
            while (zeros > 1) { // @13
                if (nums[left] == 0) { // @14
                    zeros -= 1; // @15
                }
                left += 1; // @17
            }
            best = std::max(best, right - left); // @19
        }
        return best; // @21
    }
};
%%
auto nums = in.ints();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 1 到 64 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 1, "nums 每个值应在 0 至 1 之间。"s);
}
return s.longestSubarray(nums);
