class Solution {
public:
    int maxSubArrayLen(vector<int>& nums, int k) { // @5
        unordered_map<int, int> earliest = unordered_map<int, int>(); // @6
        earliest[0] = 0; // @7
        int prefix = 0; // @8
        int best = 0; // @9
        for (int i = 0; i < int(nums.size()); ++i) { // @10
            prefix += nums[i]; // @11
            int need = prefix - k; // @12
            if (earliest.contains(need)) { // @13
                best = std::max(best, i + 1 - earliest[need]); // @14
            }
            if (!earliest.contains(prefix)) { // @16
                earliest[prefix] = i + 1; // @17
            }
        }
        return best; // @20
    }
};
%%
auto nums = in.ints();
auto k = in.num();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 48, "nums 长度应在 0 到 48 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
in.check(-100000000 <= k && k <= 100000000, "k 取值为 -100000000 至 100000000。"s);
return s.maxSubArrayLen(nums, k);
