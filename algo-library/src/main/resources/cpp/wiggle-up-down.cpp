class Solution {
public:
    int wiggleMaxLength(vector<int>& nums) { // @5
        if (int(nums.size()) == 0) { // @6
            return 0; // @7
        }
        int up = 1; // @9
        int down = 1; // @10
        for (int i = 1; i < int(nums.size()); ++i) { // @11
            if (nums[i] > nums[i - 1]) { // @12
                up = down + 1; // @13
            }
            if (nums[i] < nums[i - 1]) { // @15
                down = up + 1; // @16
            }
        }
        return std::max(up, down); // @19
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 36, "nums 长度应在 0 到 36 之间。"s);
for (int item : nums) {
    in.check(-2147483648LL <= item && item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。"s);
}
return s.wiggleMaxLength(nums);
