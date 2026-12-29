class Solution {
public:
    int findRepeatNumber(vector<int>& nums) { // @5
        unordered_set<int> seen = unordered_set<int>(); // @6
        for (int x : nums) { // @7
            if (seen.contains(x)) { // @8
                return x; // @9
            }
            seen.insert(x); // @11
        }
        return -1; // @13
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
