class Solution {
public:
    int findLengthOfLCIS(vector<int>& nums) { // @5
        int start = 0; // @6
        int best = 0; // @7
        for (int i = 0; i < int(nums.size()); ++i) { // @8
            if (i > 0 && nums[i] <= nums[i - 1]) { // @9
                start = i; // @10
            }
            best = std::max(best, i - start + 1); // @12
        }
        return best; // @14
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
return s.findLengthOfLCIS(nums);
