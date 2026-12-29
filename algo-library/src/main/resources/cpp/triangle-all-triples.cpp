class Solution {
public:
    long long largestPerimeter(vector<int>& nums) { // @5
        long long best = 0LL; // @6
        for (int i = 0; i < int(nums.size()); ++i) { // @7
            for (int j = i + 1; j < int(nums.size()); ++j) { // @8
                for (int k = j + 1; k < int(nums.size()); ++k) { // @9
                    long long total = static_cast<long long>(nums[i]) + nums[j] + nums[k]; // @10
                    int longest = std::max(nums[i], std::max(nums[j], nums[k])); // @11
                    if (total - longest > longest) { // @12
                        best = std::max(best, total); // @13
                    }
                }
            }
        }
        return best; // @18
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 20, "nums 长度应在 0 到 20 之间。"s);
for (int item : nums) {
    in.check(1 <= item && item <= 1000000000, "nums 每个值应在 1 至 1000000000 之间。"s);
}
return s.largestPerimeter(nums);
