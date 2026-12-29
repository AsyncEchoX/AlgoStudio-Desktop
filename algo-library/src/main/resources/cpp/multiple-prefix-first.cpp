class Solution {
public:
    bool checkSubarraySum(vector<int>& nums, int k) { // @5
        unordered_map<int, int> first = unordered_map<int, int>(); // @6
        first[0] = 0; // @7
        int remain = 0; // @8
        for (int i = 0; i < int(nums.size()); ++i) { // @9
            remain = (remain + nums[i]) % k; // @10
            if (first.contains(remain)) { // @11
                if (i + 1 - first[remain] >= 2) { // @12
                    return true; // @13
                }
            } else { // @15
                first[remain] = i + 1; // @16
            }
        }
        return false; // @19
    }
};
%%
auto nums = in.ints();
auto k = in.num();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 1000000, "nums 每个值应在 0 至 1000000 之间。"s);
}
in.check(1 <= k && k <= 2147483647, "k 取值为 1 至 2147483647。"s);
return s.checkSubarraySum(nums, k);
