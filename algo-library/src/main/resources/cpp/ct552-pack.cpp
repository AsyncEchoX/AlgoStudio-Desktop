class Solution {
public:
    int waysToChange(int n) { // @5
        vector<int> coins = {1, 5, 10, 25}; // @6
        vector<int> dp(n + 1); // @7
        dp[0] = 1; // @8
        for (int coin : coins) { // @9
            for (int j = coin; j <= n; ++j) { // @10
                dp[j] = (dp[j] + dp[j - coin]) % 1000000007; // @11
            }
        }
        return dp[n]; // @14
    }
};
%%
return s.waysToChange(in.range(in.num(),0,300));
