class Solution {
public:
    int longestSubarray(vector<int>& nums) { // @5
        int previous = 0; // @6
        int current = 0; // @7
        int best = 0; // @8
        for (int value : nums) { // @9
            if (value == 0) { // @10
                previous = current; // @11
                current = 0; // @12
            } else { // @13
                current += 1; // @14
            }
            best = std::max(best, previous + current); // @16
        }
        return std::min(best, int(nums.size()) - 1); // @18
    }
};
%%
auto nums = in.ints();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 1 到 64 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 1, "nums 每个值应在 0 至 1 之间。"s);
}
return s.longestSubarray(nums);
