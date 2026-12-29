class Solution {
public:
    int subarraysDivByK(vector<int>& nums, int k) { // @5
        unordered_map<int, int> freq = unordered_map<int, int>(); // @6
        freq[0] = 1; // @7
        int remain = 0; // @8
        int total = 0; // @9
        for (int x : nums) { // @10
            remain = ((remain + x) % k + k) % k; // @11
            int count = (freq.contains(remain) ? freq.at(remain) : 0); // @12
            total += count; // @13
            freq[remain] = count + 1; // @14
        }
        return total; // @16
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
