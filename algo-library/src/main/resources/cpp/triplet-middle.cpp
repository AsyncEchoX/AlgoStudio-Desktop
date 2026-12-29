class Solution {
public:
    bool increasingTriplet(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        if (n < 3) { // @7
            return false; // @8
        }
        vector<int> high = vector<int>(n); // @10
        high[n - 1] = nums[n - 1]; // @11
        for (int i = n - 2; i > -1; --i) { // @12
            high[i] = std::max(nums[i], high[i + 1]); // @13
        }
        int low = nums[0]; // @15
        for (int i = 1; i < n - 1; ++i) { // @16
            if (low < nums[i] && nums[i] < high[i + 1]) { // @17
                return true; // @18
            }
            low = std::min(low, nums[i]); // @20
        }
        return false; // @22
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-2147483648LL <= item && item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。"s);
}
return s.increasingTriplet(nums);
