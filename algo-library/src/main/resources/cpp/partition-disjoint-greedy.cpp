class Solution {
public:
    int partitionDisjoint(vector<int>& nums) { // @5
        int leftMax = nums[0]; // @6
        int seenMax = nums[0]; // @7
        int size = 1; // @8
        for (int i = 1; i < int(nums.size()); ++i) { // @9
            seenMax = std::max(seenMax, nums[i]); // @10
            if (nums[i] < leftMax) { // @11
                size = i + 1; // @12
                leftMax = seenMax; // @13
            }
        }
        return size; // @16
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
