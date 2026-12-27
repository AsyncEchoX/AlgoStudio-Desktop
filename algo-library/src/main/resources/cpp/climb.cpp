class Solution {
public:
    int climbStairs(int n) { // @5
        vector<int> dp(n + 1, 0); // @6
        dp[0] = 1; // @7
        if (n >= 1) { // @8
            dp[1] = dp[0]; // @9
        }
        for (int i = 2; i <= n; ++i) { // @11
            dp[i] = dp[i - 1] + dp[i - 2]; // @12
        }
        return dp[n]; // @14
    }
};
%%
return s.climbStairs(in.range(in.num(), 0, 45));
