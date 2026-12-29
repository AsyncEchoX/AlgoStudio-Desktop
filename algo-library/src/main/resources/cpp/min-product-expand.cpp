class Solution {
public:
    long long maxMinProduct(vector<int>& nums) { // @5
        long long best = 0LL; // @6
        for (int left = 0; left < int(nums.size()); ++left) { // @7
            long long total = 0LL; // @8
            int minimum = nums[left]; // @9
            for (int right = left; right < int(nums.size()); ++right) { // @10
                total += nums[right]; // @11
                minimum = std::min(minimum, nums[right]); // @12
                best = std::max(best, total * minimum); // @13
            }
        }
        return best; // @16
    }
};
%%
auto nums = in.ints();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 48, "nums 长度应在 1 到 48 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 100000000, "nums 每个值应在 0 至 100000000 之间。"s);
}
return s.maxMinProduct(nums);
