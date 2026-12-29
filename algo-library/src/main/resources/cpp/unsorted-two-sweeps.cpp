class Solution {
public:
    int findUnsortedSubarray(vector<int>& nums) { // @5
        if (int(nums.size()) < 2) { // @6
            return 0; // @7
        }
        int high = nums[0]; // @9
        int right = -1; // @10
        for (int i = 1; i < int(nums.size()); ++i) { // @11
            if (nums[i] < high) { // @12
                right = i; // @13
            }
            high = std::max(high, nums[i]); // @15
        }
        if (right < 0) { // @17
            return 0; // @18
        }
        int low = nums[int(nums.size()) - 1]; // @20
        int left = right; // @21
        for (int i = int(nums.size()) - 2; i > -1; --i) { // @22
            if (nums[i] > low) { // @23
                left = i; // @24
            }
            low = std::min(low, nums[i]); // @26
        }
        return right - left + 1; // @28
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-2147483648LL <= item && item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。"s);
}
return s.findUnsortedSubarray(nums);
