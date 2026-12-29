class Solution {
public:
    int minOperations(vector<int>& nums, int x) { // @5
        int target = 0; // @6
        for (int value : nums) { // @7
            target += value; // @8
        }
        target -= x; // @10
        if (target < 0) { // @11
            return -1; // @12
        }
        int left = 0; // @14
        int current = 0; // @15
        int best = target == 0 ? 0 : -1; // @16
        for (int right = 0; right < int(nums.size()); ++right) { // @17
            current += nums[right]; // @18
            while (current > target) { // @19
                current -= nums[left]; // @20
                left += 1; // @21
            }
            if (current == target) { // @23
                best = std::max(best, right - left + 1); // @24
            }
        }
        return best < 0 ? -1 : int(nums.size()) - best; // @27
    }
};
%%
auto nums = in.ints();
auto x = in.num();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 60, "nums 长度应在 1 到 60 之间。"s);
for (int item : nums) {
    in.check(1 <= item && item <= 1000000, "nums 每个值应在 1 至 1000000 之间。"s);
}
in.check(0 <= x && x <= 1000000000, "x 取值为 0 至 1000000000。"s);
return s.minOperations(nums, x);
