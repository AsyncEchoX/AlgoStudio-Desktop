class Solution {
public:
    int stoneGameVII(const vector<int>& stones) { // @5
        int n = int(stones.size()); // @6
        vector<vector<int>> dp(n, vector<int>(n)); // @7
        for (int i = 1; i < n; ++i) { // @8
            dp[i - 1][i] = max(stones[i - 1], stones[i]); // @9
        }
        for (int size = 3; size <= n; ++size) { // @11
            for (int l = 0; l <= n - size; ++l) { // @12
                int r = l + size - 1; // @13
                int mid = dp[l + 1][r - 1]; // @14
                int left = min(stones[l + 1] + dp[l + 2][r], stones[r] + mid); // @15
                int right = min(stones[l] + mid, stones[r - 1] + dp[l][r - 2]); // @16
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
