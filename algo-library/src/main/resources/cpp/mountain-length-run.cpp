class Solution {
public:
    int longestMountain(vector<int>& nums) { // @5
        int up = 0; // @6
        int down = 0; // @7
        int best = 0; // @8
        for (int i = 1; i < int(nums.size()); ++i) { // @9
            if (nums[i] == nums[i - 1] || down > 0 && nums[i] > nums[i - 1]) { // @10
                up = 0; // @11
                down = 0; // @12
            }
            if (nums[i] > nums[i - 1]) { // @14
                up += 1; // @15
            }
            if (nums[i] < nums[i - 1]) { // @17
                down += 1; // @18
            }
            if (up > 0 && down > 0) { // @20
                best = std::max(best, up + down + 1); // @21
            }
        }
        return best; // @24
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 1000000, "nums 每个值应在 0 至 1000000 之间。"s);
}
return s.longestMountain(nums);
