class Solution {
public:
    int numSquares(int n) { // @5
        vector<int> dp(n + 1, 0); // @6
        for (int i = 1; i <= n; ++i) { // @7
            dp[i] = i; // @8
            for (int j = 1; j <= i / j; ++j) { // @9
                int square = j * j; // @10
                int candidate = dp[i - square] + 1; // @11
                dp[i] = min(dp[i], candidate); // @12
            }
        }
        return dp[n]; // @15
    }
};
%%
return s.numSquares(in.range(in.num(), 0, 80));
