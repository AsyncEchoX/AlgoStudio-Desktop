class Solution {
public:
    double largestSumOfAverages(const vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        vector<double> prefix(n + 1); // @7
        vector<vector<double>> dp(k + 1, vector<double>(n + 1)); // @8
        for (int i = 1; i <= n; ++i) { // @9
            prefix[i] = prefix[i - 1] + nums[i - 1]; // @10
            dp[1][i] = prefix[i] / i; // @11
        }
        for (int g = 2; g <= k; ++g) { // @13
            for (int i = g; i <= n; ++i) { // @14
                for (int j = g - 1; j < i; ++j) { // @15
                    double score = dp[g - 1][j] + (prefix[i] - prefix[j]) / (i - j); // @16
                    dp[g][i] = max(dp[g][i], score); // @17
                }
            }
        }
        return dp[k][n]; // @21
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,10);
for(int z:a) in.range(z,1,10000);
int b=in.range(in.num(),1,10);
in.range(b,1,int(a.size()));
return s.largestSumOfAverages(a, b);
