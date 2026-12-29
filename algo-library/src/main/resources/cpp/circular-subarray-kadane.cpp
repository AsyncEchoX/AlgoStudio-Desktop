class Solution {
public:
    int maxSubarraySumCircular(vector<int>& nums) { // @5
        int total = nums[0]; // @6
        int high = nums[0]; // @7
        int low = nums[0]; // @8
        int best = nums[0]; // @9
        int worst = nums[0]; // @10
        for (int i = 1; i < int(nums.size()); ++i) { // @11
            int x = nums[i]; // @12
            total += x; // @13
            high = std::max(x, high + x); // @14
            low = std::min(x, low + x); // @15
            best = std::max(best, high); // @16
            worst = std::min(worst, low); // @17
        }
        if (best < 0) { // @19
            return best; // @20
        }
        return std::max(best, total - worst); // @22
    }
};
%%
auto nums = in.ints();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 48, "nums 长度应在 1 到 48 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
return s.maxSubarraySumCircular(nums);
