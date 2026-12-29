class Solution {
public:
    int sumSubarrayMins(vector<int>& nums) { // @5
        vector<int> stack = vector<int>(); // @6
        long long total = static_cast<long long>(0); // @7
        for (int right = 0; right < int(nums.size()) + 1; ++right) { // @8
            while (int(stack.size()) > 0 && (right == int(nums.size()) || nums[stack.back()] >= nums[right])) { // @9
                int mid = stack.back(); // @10
                stack.pop_back(); // @11
                int left = int(stack.size()) > 0 ? stack.back() : -1; // @12
                int ways = (mid - left) * (right - mid); // @13
                total = (total + static_cast<long long>(nums[mid]) * ways) % 1000000007; // @14
            }
            if (right < int(nums.size())) { // @16
                stack.push_back(right); // @17
            }
        }
        return static_cast<int>(total); // @20
    }
};
%%
auto nums = in.ints();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 56, "nums 长度应在 1 到 56 之间。"s);
for (int item : nums) {
    in.check(1 <= item && item <= 1000000000, "nums 每个值应在 1 至 1000000000 之间。"s);
}
return s.sumSubarrayMins(nums);
