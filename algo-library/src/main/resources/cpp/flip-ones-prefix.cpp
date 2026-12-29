class Solution {
public:
    int longestOnes(vector<int>& nums, int k) { // @5
        vector<int> prefix = vector<int>(int(nums.size()) + 1); // @6
        int best = 0; // @7
        for (int end = 1; end < int(nums.size()) + 1; ++end) { // @8
            prefix[end] = prefix[end - 1] + 1 - nums[end - 1]; // @9
            int left = 0; // @10
            int right = end; // @11
            while (left < right) { // @12
                int mid = (left + right) / 2; // @13
                if (prefix[mid] < prefix[end] - k) { // @14
                    left = mid + 1; // @15
                } else { // @16
                    right = mid; // @17
                }
            }
            best = std::max(best, end - left); // @20
        }
        return best; // @22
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
