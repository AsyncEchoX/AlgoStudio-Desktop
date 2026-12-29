class Solution {
public:
    int findInMountainArray(vector<int>& nums, int target) { // @5
        for (int i = 0; i < int(nums.size()); ++i) { // @6
            if (nums[i] == target) { // @7
                return i; // @8
            }
        }
        return -1; // @11
    }
};
%%
auto nums = in.ints();
auto target = in.num();
in.check(3 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 3 到 64 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 1000000000, "nums 每个值应在 0 至 1000000000 之间。"s);
}
in.check(0 <= target && target <= 1000000000, "target 取值为 0 至 1000000000。"s);
int peakCheck = 1;
while (peakCheck < int(nums.size()) && nums[peakCheck - 1] < nums[peakCheck]) {
    peakCheck += 1;
}
in.check(1 < peakCheck && peakCheck < int(nums.size()), "峰值不能在端点。"s);
for (int jIn = peakCheck; jIn < int(nums.size()); ++jIn) {
    in.check(nums[jIn] < nums[jIn - 1], "越过峰值后必须严格下降。"s);
}
return s.findInMountainArray(nums, target);
