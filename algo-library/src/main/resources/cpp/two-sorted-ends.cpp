class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) { // @5
        int left = 0; // @6
        int right = int(nums.size()) - 1; // @7
        while (left < right) { // @8
            int total = nums[left] + nums[right]; // @9
            if (total == target) { // @10
                return vector<int>{left + 1, right + 1}; // @11
            }
            if (total < target) { // @13
                left += 1; // @14
            } else { // @15
                right -= 1; // @16
            }
        }
        return vector<int>{}; // @19
    }
};
%%
auto nums = in.ints();
auto target = in.num();
in.check(2 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 2 到 64 之间。"s);
for (int item : nums) {
    in.check(-1000000000 <= item && item <= 1000000000, "nums 每个值应在 -1000000000 至 1000000000 之间。"s);
}
for (int z = 1; z < int(nums.size()); ++z) {
    in.check(nums[z - 1] <= nums[z], "输入需要非递减。"s);
}
in.check(-1000000000 <= target && target <= 1000000000, "target 取值为 -1000000000 至 1000000000。"s);
int found = 0;
for (int iIn = 0; iIn < int(nums.size()); ++iIn) {
    for (int jIn = iIn + 1; jIn < int(nums.size()); ++jIn) {
        if (nums[iIn] + nums[jIn] == target) {
            found += 1;
        }
    }
}
in.check(found == 1, "需要恰好一对满足目标和的下标。"s);
return s.twoSum(nums, target);
