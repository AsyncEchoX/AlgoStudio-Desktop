class Solution {
public:
    int findMaximumXOR(vector<int>& nums) { // @5
        int best = 0; // @6
        for (int i = 0; i < int(nums.size()); ++i) { // @7
            for (int j = i + 1; j < int(nums.size()); ++j) { // @8
                int value = nums[i] ^ nums[j]; // @9
                best = std::max(best, value); // @10
            }
        }
        return best; // @13
    }
};
%%
auto nums = in.ints();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 16, "nums 长度应在 1 到 16 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 2147483647, "nums 每个值应在 0 至 2147483647 之间。"s);
}
return s.findMaximumXOR(nums);
