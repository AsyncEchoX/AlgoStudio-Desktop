class Solution {
public:
    int maxDotProduct(const vector<int>& nums1, const vector<int>& nums2) { // @5
        int m = int(nums1.size()); // @6
        int n = int(nums2.size()); // @7
        vector<vector<int>> dp(m + 1, vector<int>(n + 1)); // @8
        for (int i = 0; i <= m; ++i) { // @9
            dp[i][0] = -100000000; // @10
        }
        for (int j = 1; j <= n; ++j) { // @12
            dp[0][j] = -100000000; // @13
        }
        for (int i = 1; i <= m; ++i) { // @15
            for (int j = 1; j <= n; ++j) { // @16
                int product = nums1[i - 1] * nums2[j - 1]; // @17
                int pair = product + max(0, dp[i - 1][j - 1]); // @18
                dp[i][j] = max(pair, max(dp[i - 1][j], dp[i][j - 1])); // @19
            }
        }
        return dp[m][n]; // @22
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,40);
for(int z:a) in.range(z,-1000,1000);
auto b=in.ints(); in.range(int(b.size()),1,40);
for(int z:b) in.range(z,-1000,1000);
return s.maxDotProduct(a, b);
