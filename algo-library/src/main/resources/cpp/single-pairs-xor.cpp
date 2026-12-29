class Solution {
public:
    int singleNonDuplicate(vector<int>& nums) { // @5
        int result = 0; // @6
        for (int x : nums) { // @7
            result ^= x; // @8
        }
        return result; // @10
    }
};
%%
auto nums = in.ints();
for (int z = 1; z < int(nums.size()); ++z) {
    in.check(nums[z - 1] <= nums[z], "输入需要非递减。"s);
}
in.check(1 <= int(nums.size()) && int(nums.size()) <= 81, "数组长度在 1 至 81 之间。"s);
int startIn = 0;
int singles = 0;
while (startIn < int(nums.size())) {
    int endIn = startIn + 1;
    while (endIn < int(nums.size()) && nums[startIn] == nums[endIn]) {
        endIn += 1;
    }
    in.check(endIn - startIn <= 2, "每个数最多出现两次。"s);
    if (endIn - startIn == 1) {
        singles += 1;
    }
    startIn = endIn;
}
in.check(singles == 1, "只能有一个数字出现一次。"s);
return s.singleNonDuplicate(nums);
