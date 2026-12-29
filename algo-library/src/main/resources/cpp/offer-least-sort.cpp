class Solution {
public:
    vector<int> smallestK(vector<int>& nums, int k) { // @5
        if (k == 0) { // @6
            return vector<int>(0); // @7
        }
        sort(nums.begin(), nums.end()); // @9
        vector<int> result = vector<int>(nums.begin() + 0, nums.begin() + k); // @10
        return result; // @11
    }
};
%%
auto nums = in.ints();
auto k = in.num();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 48, "nums 长度应在 0 到 48 之间。"s);
for (int item : nums) {
    in.check(-10000 <= item && item <= 10000, "nums 每个值应在 -10000 至 10000 之间。"s);
}
in.check(0 <= k && k <= int(nums.size()), "k 应在 0 与数组长度之间。"s);
return s.smallestK(nums, k);
