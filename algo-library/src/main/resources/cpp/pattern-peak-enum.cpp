class Solution {
public:
    bool find132pattern(vector<int>& nums) { // @5
        if (int(nums.size()) < 3) { // @6
            return false; // @7
        }
        int low = nums[0]; // @9
        for (int j = 1; j < int(nums.size()) - 1; ++j) { // @10
            for (int k = j + 1; k < int(nums.size()); ++k) { // @11
                if (low < nums[k] && nums[k] < nums[j]) { // @12
                    return true; // @13
                }
            }
            low = std::min(low, nums[j]); // @16
        }
        return false; // @18
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 48, "nums 长度应在 0 到 48 之间。"s);
for (int item : nums) {
    in.check(-2147483648LL <= item && item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。"s);
}
return s.find132pattern(nums);
