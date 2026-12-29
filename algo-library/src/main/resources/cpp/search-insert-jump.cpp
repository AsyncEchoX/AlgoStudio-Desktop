class Solution {
public:
    int searchInsert(vector<int>& nums, int target) { // @5
        int step = 1; // @6
        while (step <= int(nums.size()) && nums[step - 1] < target) { // @7
            step *= 2; // @8
        }
        int pos = 0; // @10
        while (step > 0) { // @11
            int end = pos + step; // @12
            if (end <= int(nums.size()) && nums[end - 1] < target) { // @13
                pos = end; // @14
            }
            step = step / 2; // @16
        }
        return pos; // @18
    }
};
%%
auto nums = in.ints();
auto target = in.num();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-2147483648LL <= item && item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。"s);
}
for (int z = 1; z < int(nums.size()); ++z) {
    in.check(nums[z - 1] < nums[z], "输入需要严格递增。"s);
}
return s.searchInsert(nums, target);
