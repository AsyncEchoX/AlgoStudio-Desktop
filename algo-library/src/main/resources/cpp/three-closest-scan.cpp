class Solution {
public:
    int threeSumClosest(vector<int>& nums, int target) { // @5
        int best = nums[0] + nums[1] + nums[2]; // @6
        for (int i = 0; i < int(nums.size()) - 2; ++i) { // @7
            for (int j = i + 1; j < int(nums.size()) - 1; ++j) { // @8
                for (int k = j + 1; k < int(nums.size()); ++k) { // @9
                    int total = nums[i] + nums[j] + nums[k]; // @10
                    int diff = std::abs(total - target); // @11
                    if (diff < std::abs(best - target) || diff == std::abs(best - target) && total < best) { // @12
                        best = total; // @13
                    }
                }
            }
        }
        return best; // @18
    }
};
%%
auto nums = in.ints();
auto target = in.num();
in.check(3 <= int(nums.size()) && int(nums.size()) <= 18, "nums 长度应在 3 到 18 之间。"s);
for (int item : nums) {
    in.check(-10000 <= item && item <= 10000, "nums 每个值应在 -10000 至 10000 之间。"s);
}
in.check(-100000 <= target && target <= 100000, "target 取值为 -100000 至 100000。"s);
return s.threeSumClosest(nums, target);
