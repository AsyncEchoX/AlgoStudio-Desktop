class Solution {
public:
    int maxSubArrayLen(vector<int>& nums, int k) { // @5
        int best = 0; // @6
        for (int left = 0; left < int(nums.size()); ++left) { // @7
            if (int(nums.size()) - left <= best) { // @8
                break; // @9
            }
            int total = 0; // @11
            for (int right = left; right < int(nums.size()); ++right) { // @12
                total += nums[right]; // @13
                if (total == k) { // @14
                    best = std::max(best, right - left + 1); // @15
                }
            }
        }
        return best; // @19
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
