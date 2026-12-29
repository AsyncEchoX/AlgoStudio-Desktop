class Solution {
public:
    bool canJump(vector<int>& nums) { // @5
        int goal = int(nums.size()) - 1; // @6
        for (int i = goal - 1; i > -1; --i) { // @7
            if (nums[i] >= goal - i) { // @8
                goal = i; // @9
            }
        }
        return goal == 0; // @12
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 128, "nums 长度应在 0 到 128 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 1000000000, "nums 每个值应在 0 至 1000000000 之间。"s);
}
return s.canJump(nums);
