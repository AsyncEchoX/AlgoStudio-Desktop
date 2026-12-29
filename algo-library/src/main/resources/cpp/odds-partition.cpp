class Solution {
public:
    vector<int> exchange(vector<int>& nums) { // @5
        int left = 0; // @6
        int right = int(nums.size()) - 1; // @7
        while (left < right) { // @8
            while (left < right && (nums[left] & 1) == 1) { // @9
                left += 1; // @10
            }
            while (left < right && (nums[right] & 1) == 0) { // @12
                right -= 1; // @13
            }
            if (left < right) { // @15
                int tmp = nums[left]; // @16
                nums[left] = nums[right]; // @17
                nums[right] = tmp; // @18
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
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
return s.exchange(nums);
