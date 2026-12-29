class Solution {
public:
    long long smallSum(vector<int>& nums) { // @5
        long long total = 0LL; // @6
        for (int right = 0; right < int(nums.size()); ++right) { // @7
            for (int left = 0; left < right; ++left) { // @8
                if (nums[left] < nums[right]) { // @9
                    total += nums[left]; // @10
                }
            }
        }
        return total; // @14
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 36, "nums 长度应在 0 到 36 之间。"s);
for (int item : nums) {
    in.check(-2000000000 <= item && item <= 2000000000, "nums 每个值应在 -2000000000 至 2000000000 之间。"s);
}
return s.smallSum(nums);
