class Solution {
public:
    long long largestPerimeter(vector<int>& nums) { // @5
        sort(nums.begin(), nums.end()); // @6
        for (int i = int(nums.size()) - 1; i > 1; --i) { // @7
            long long shorter = static_cast<long long>(nums[i - 2]) + nums[i - 1]; // @8
            if (shorter > nums[i]) { // @9
                return shorter + nums[i]; // @10
            }
        }
        return 0LL; // @13
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 20, "nums 长度应在 0 到 20 之间。"s);
for (int item : nums) {
    in.check(1 <= item && item <= 1000000000, "nums 每个值应在 1 至 1000000000 之间。"s);
}
return s.largestPerimeter(nums);
