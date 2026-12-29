class Solution {
public:
    int searchInsert(vector<int>& nums, int target) { // @5
        int low = 0; // @6
        int high = int(nums.size()); // @7
        while (low < high) { // @8
            int mid = low + (high - low) / 2; // @9
            if (nums[mid] < target) { // @10
                low = mid + 1; // @11
            } else { // @12
                high = mid; // @13
            }
        }
        return low; // @16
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
