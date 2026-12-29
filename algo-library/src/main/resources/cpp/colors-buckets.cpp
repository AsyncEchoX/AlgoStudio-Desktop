class Solution {
public:
    vector<int> sortColors(vector<int>& nums) { // @5
        vector<int> counts = vector<int>(3); // @6
        for (int color : nums) { // @7
            counts[color] += 1; // @8
        }
        int pos = 0; // @10
        for (int color = 0; color < 3; ++color) { // @11
            for (int j = 0; j < counts[color]; ++j) { // @12
                nums[pos] = color; // @13
                pos += 1; // @14
            }
        }
        return nums; // @17
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 128, "nums 长度应在 0 到 128 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 2, "nums 每个值应在 0 至 2 之间。"s);
}
return s.sortColors(nums);
