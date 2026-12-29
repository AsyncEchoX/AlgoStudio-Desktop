class Solution {
public:
    long long numberOfArithmeticSlices(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        long long total = 0; // @7
        vector<unordered_map<long long, long long>> dp; // @8
        for (int i = 0; i < n; ++i) { // @9
            dp.emplace_back(); // @10
            for (int j = 0; j < i; ++j) { // @11
                long long diff = static_cast<long long>(nums[i]) - nums[j]; // @12
                long long extend = dp[j].count(diff) ? dp[j].at(diff) : 0; // @13
                total += extend; // @14
                long long old = dp[i][diff]; // @15
                dp[i][diff] = old + extend + 1; // @16
            }
        }
        return total; // @19
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,32);
return s.numberOfArithmeticSlices(a);
