class Solution {
public:
    int stoneGameVII(const vector<int>& stones) { // @5
        int n = int(stones.size()); // @6
        vector<vector<int>> dp(n, vector<int>(n)); // @7
        vector<int> sum(n + 1); // @8
        for (int i = 0; i < n; ++i) { // @9
            sum[i + 1] = sum[i] + stones[i]; // @10
        }
        for (int size = 2; size <= n; ++size) { // @12
            for (int l = 0; l <= n - size; ++l) { // @13
                int r = l + size - 1; // @14
                int left = sum[r + 1] - sum[l + 1] - dp[l + 1][r]; // @15
                int right = sum[r] - sum[l] - dp[l][r - 1]; // @16
                dp[l][r] = max(left, right); // @17
            }
        }
        return dp[0][n - 1]; // @20
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),2,48);
for(int z:a) in.range(z,1,1000);
return s.stoneGameVII(a);
