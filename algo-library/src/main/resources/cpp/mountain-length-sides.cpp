class Solution {
public:
    int longestMountain(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> left = vector<int>(n); // @7
        vector<int> right = vector<int>(n); // @8
        for (int i = 1; i < n; ++i) { // @9
            if (nums[i] > nums[i - 1]) { // @10
                left[i] = left[i - 1] + 1; // @11
            }
        }
        for (int i = n - 2; i > -1; --i) { // @14
            if (nums[i] > nums[i + 1]) { // @15
                right[i] = right[i + 1] + 1; // @16
            }
        }
        int best = 0; // @19
        for (int i = 0; i < n; ++i) { // @20
            if (left[i] > 0 && right[i] > 0) { // @21
                best = std::max(best, left[i] + right[i] + 1); // @22
            }
        }
        return best; // @25
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 1000000, "nums 每个值应在 0 至 1000000 之间。"s);
}
return s.longestMountain(nums);
