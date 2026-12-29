class Solution {
public:
    int findMin(vector<int>& nums) { // @5
        for (int i = 1; i < int(nums.size()); ++i) { // @6
            if (nums[i] < nums[i - 1]) { // @7
                return nums[i]; // @8
            }
        }
        return nums[0]; // @11
    }
};
%%
auto nums = in.ints();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 1 到 64 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
int drops = 0;
for (int iIn = 0; iIn < int(nums.size()); ++iIn) {
    if (nums[iIn] > nums[(iIn + 1) % int(nums.size())]) {
        drops += 1;
    }
}
in.check(drops <= 1, "输入必须由非递减数组旋转得到。"s);
return s.findMin(nums);
