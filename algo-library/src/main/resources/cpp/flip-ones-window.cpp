class Solution {
public:
    int longestOnes(vector<int>& nums, int k) { // @5
        int left = 0; // @6
        int zeros = 0; // @7
        int best = 0; // @8
        for (int right = 0; right < int(nums.size()); ++right) { // @9
            if (nums[right] == 0) { // @10
                zeros += 1; // @11
            }
            while (zeros > k) { // @13
                if (nums[left] == 0) { // @14
                    zeros -= 1; // @15
                }
                left += 1; // @17
            }
            best = std::max(best, right - left + 1); // @19
        }
        return best; // @21
    }
};
%%
auto nums = in.ints();
auto k = in.num();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 80, "nums 长度应在 0 到 80 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 1, "nums 每个值应在 0 至 1 之间。"s);
}
in.check(0 <= k && k <= int(nums.size()), "可改次数不能超过数组长度。"s);
return s.longestOnes(nums, k);
