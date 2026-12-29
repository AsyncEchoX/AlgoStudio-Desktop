class Solution {
public:
    int maximumProduct(vector<int>& nums) { // @5
        sort(nums.begin(), nums.end()); // @6
        int n = int(nums.size()); // @7
        int big = nums[n - 1] * nums[n - 2] * nums[n - 3]; // @8
        int mixed = nums[0] * nums[1] * nums[n - 1]; // @9
        return std::max(big, mixed); // @10
    }
};
%%
auto nums = in.ints();
in.check(3 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 3 到 64 之间。"s);
for (int item : nums) {
    in.check(-1000 <= item && item <= 1000, "nums 每个值应在 -1000 至 1000 之间。"s);
}
return s.maximumProduct(nums);
