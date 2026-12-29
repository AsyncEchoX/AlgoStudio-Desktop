class Solution {
public:
    int minOperations(vector<int>& nums, int x) { // @5
        unordered_map<int, int> prefix = unordered_map<int, int>(); // @6
        prefix[0] = 0; // @7
        int n = int(nums.size()); // @8
        int total = 0; // @9
        for (int i = 0; i < n; ++i) { // @10
            total += nums[i]; // @11
            prefix[total] = i + 1; // @12
        }
        int best = n + 1; // @14
        int suffix = 0; // @15
        for (int count = 0; count < n + 1; ++count) { // @16
            if (count > 0) { // @17
                suffix += nums[n - count]; // @18
            }
            int need = x - suffix; // @20
            if (prefix.contains(need) && prefix[need] + count <= n) { // @21
                best = std::min(best, prefix[need] + count); // @22
            }
        }
        return best > n ? -1 : best; // @25
    }
};
%%
auto nums = in.ints();
auto x = in.num();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 60, "nums 长度应在 1 到 60 之间。"s);
for (int item : nums) {
    in.check(1 <= item && item <= 1000000, "nums 每个值应在 1 至 1000000 之间。"s);
}
in.check(0 <= x && x <= 1000000000, "x 取值为 0 至 1000000000。"s);
return s.minOperations(nums, x);
