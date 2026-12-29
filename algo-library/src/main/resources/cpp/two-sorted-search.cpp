class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) { // @5
        for (int i = 0; i < int(nums.size()) - 1; ++i) { // @6
            int need = target - nums[i]; // @7
            int left = i + 1; // @8
            int right = int(nums.size()); // @9
            while (left < right) { // @10
                int mid = (left + right) / 2; // @11
                if (nums[mid] == need) { // @12
                    return vector<int>{i + 1, mid + 1}; // @13
                }
                if (nums[mid] < need) { // @15
                    left = mid + 1; // @16
                } else { // @17
                    right = mid; // @18
                }
            }
        }
        return vector<int>{}; // @22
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
