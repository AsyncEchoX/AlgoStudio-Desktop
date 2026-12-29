class Solution {
public:
    int findRepeatNumber(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int result = -1; // @7
        for (int i = 0; i < n; ++i) { // @8
            int x = nums[i] % n; // @9
            if (nums[x] >= n) { // @10
                result = x; // @11
                break; // @12
            }
            nums[x] += n; // @14
        }
        for (int i = 0; i < n; ++i) { // @16
            nums[i] %= n; // @17
        }
        return result; // @19
    }
};
%%
auto nums = in.ints();
in.check(2 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 2 到 64 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 63, "nums 每个值应在 0 至 63 之间。"s);
}
unordered_set<int> distinctIn = unordered_set<int>();
for (int xIn : nums) {
    in.check(xIn < int(nums.size()), "每项应小于数组长度。"s);
    distinctIn.insert(xIn);
}
in.check(int(distinctIn.size()) < int(nums.size()), "需要至少一组重复值。"s);
return s.findRepeatNumber(nums);
