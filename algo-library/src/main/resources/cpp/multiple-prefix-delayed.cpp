class Solution {
public:
    bool checkSubarraySum(vector<int>& nums, int k) { // @5
        unordered_set<int> available = unordered_set<int>(); // @6
        int previous = 0; // @7
        for (int x : nums) { // @8
            int current = (previous + x) % k; // @9
            if (available.contains(current)) { // @10
                return true; // @11
            }
            available.insert(previous); // @13
            previous = current; // @14
        }
        return false; // @16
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
