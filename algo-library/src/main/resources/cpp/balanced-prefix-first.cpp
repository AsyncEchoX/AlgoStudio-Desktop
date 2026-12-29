class Solution {
public:
    int findMaxLength(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> first = vector<int>(2 * n + 1); // @7
        fill(first.begin(), first.end(), -1); // @8
        first[n] = 0; // @9
        int balance = 0; // @10
        int best = 0; // @11
        for (int i = 0; i < n; ++i) { // @12
            balance += nums[i] == 1 ? 1 : -1; // @13
            int slot = balance + n; // @14
            if (first[slot] < 0) { // @15
                first[slot] = i + 1; // @16
            } else { // @17
                best = std::max(best, i + 1 - first[slot]); // @18
            }
        }
        return best; // @21
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 1, "nums 每个值应在 0 至 1 之间。"s);
}
return s.findMaxLength(nums);
