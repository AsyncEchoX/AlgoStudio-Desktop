class Solution {
public:
    long long numberOfArithmeticSlices(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        long long total = 0; // @7
        vector<vector<long long>> dp(n, vector<long long>(n)); // @8
        for (int i = 1; i < n; ++i) { // @9
            for (int j = 0; j < i; ++j) { // @10
                long long diff = static_cast<long long>(nums[i]) - nums[j]; // @11
                dp[j][i] = 1; // @12
                for (int k = 0; k < j; ++k) { // @13
                    long long prev = static_cast<long long>(nums[j]) - nums[k]; // @14
                    if (prev == diff) { // @15
                        dp[j][i] += dp[k][j]; // @16
                    }
                }
                total += dp[j][i] - 1; // @19
            }
        }
        return total; // @22
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,32);
return s.numberOfArithmeticSlices(a);
