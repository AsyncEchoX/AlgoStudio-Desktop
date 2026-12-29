class Solution {
public:
    int maximumGap(vector<int>& nums) { // @5
        sort(nums.begin(), nums.end()); // @6
        int best = 0; // @7
        for (int i = 1; i < int(nums.size()); ++i) { // @8
            best = std::max(best, nums[i] - nums[i - 1]); // @9
        }
        return best; // @11
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 1000000000, "nums 每个值应在 0 至 1000000000 之间。"s);
}
return s.maximumGap(nums);
