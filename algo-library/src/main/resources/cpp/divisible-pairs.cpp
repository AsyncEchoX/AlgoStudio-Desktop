class Solution {
public:
    int subarraysDivByK(vector<int>& nums, int k) { // @5
        vector<int> prefix = vector<int>(int(nums.size()) + 1); // @6
        for (int i = 0; i < int(nums.size()); ++i) { // @7
            prefix[i + 1] = ((prefix[i] + nums[i]) % k + k) % k; // @8
        }
        sort(prefix.begin(), prefix.end()); // @10
        int start = 0; // @11
        int total = 0; // @12
        while (start < int(prefix.size())) { // @13
            int end = start + 1; // @14
            while (end < int(prefix.size()) && prefix[end] == prefix[start]) { // @15
                end += 1; // @16
            }
            int count = end - start; // @18
            total += count * (count - 1) / 2; // @19
            start = end; // @20
        }
        return total; // @22
    }
};
%%
auto nums = in.ints();
auto k = in.num();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
in.check(1 <= k && k <= 1000000, "k 取值为 1 至 1000000。"s);
return s.subarraysDivByK(nums, k);
