class Solution {
public:
    vector<int> sortArrayByParity(vector<int>& nums) { // @5
        int left = 0; // @6
        int right = int(nums.size()) - 1; // @7
        while (left < right) { // @8
            while (left < right && nums[left] % 2 == 0) { // @9
                left += 1; // @10
            }
            while (left < right && nums[right] % 2 != 0) { // @12
                right -= 1; // @13
            }
            if (left < right) { // @15
                int saved = nums[left]; // @16
                nums[left] = nums[right]; // @17
                nums[right] = saved; // @18
                left += 1; // @19
                right -= 1; // @20
            }
        }
        return nums; // @23
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 1000000, "nums 每个值应在 0 至 1000000 之间。"s);
}
return s.sortArrayByParity(nums);
