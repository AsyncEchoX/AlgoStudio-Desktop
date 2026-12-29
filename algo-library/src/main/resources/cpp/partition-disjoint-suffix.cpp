class Solution {
public:
    int partitionDisjoint(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> suffix = vector<int>(n); // @7
        suffix[n - 1] = nums[n - 1]; // @8
        for (int i = n - 2; i > -1; --i) { // @9
            suffix[i] = std::min(nums[i], suffix[i + 1]); // @10
        }
        int high = nums[0]; // @12
        for (int i = 1; i < n; ++i) { // @13
            high = std::max(high, nums[i - 1]); // @14
            if (high <= suffix[i]) { // @15
                return i; // @16
            }
        }
        return -1; // @19
    }
};
%%
auto nums = in.ints();
in.check(2 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 2 到 64 之间。"s);
for (int item : nums) {
    in.check(-2147483648LL <= item && item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。"s);
}
int boundIn = nums[0];
int maxIn = nums[0];
int stopIn = 0;
for (int iIn = 1; iIn < int(nums.size()); ++iIn) {
    maxIn = std::max(maxIn, nums[iIn]);
    if (nums[iIn] < boundIn) {
        boundIn = maxIn;
        stopIn = iIn;
    }
}
in.check(stopIn < int(nums.size()) - 1, "需要能切成两个合法的非空部分。"s);
return s.partitionDisjoint(nums);
