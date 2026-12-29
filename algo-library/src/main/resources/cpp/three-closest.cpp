class Solution {
public:
    int threeSumClosest(vector<int>& nums, int target) { // @5
        sort(nums.begin(), nums.end()); // @6
        int best = nums[0] + nums[1] + nums[2]; // @7
        for (int i = 0; i < int(nums.size()) - 2; ++i) { // @8
            int left = i + 1; // @9
            int right = int(nums.size()) - 1; // @10
            while (left < right) { // @11
                int total = nums[i] + nums[left] + nums[right]; // @12
                int gap = std::abs(total - target); // @13
                if (gap < std::abs(best - target) || gap == std::abs(best - target) && total < best) { // @14
                    best = total; // @15
                }
                if (total == target) { // @17
                    return total; // @18
                }
                if (total < target) { // @20
                    left += 1; // @21
                } else { // @22
                    right -= 1; // @23
                }
            }
        }
        return best; // @27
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
