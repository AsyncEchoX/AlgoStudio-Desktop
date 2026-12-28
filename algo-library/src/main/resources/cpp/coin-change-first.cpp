class Solution {
public:
    int coinChange(vector<int>& coins, int amount) { // @5
        int inf = amount + 1; // @6
        vector<int> dp(amount + 1); // @7
        fill(dp.begin(), dp.end(), inf); // @8
        dp[0] = 0; // @9
        for (int coin : coins) { // @10
            for (int x = coin; x <= amount; x++) { // @11
                int take = dp[x - coin] + 1; // @12
                dp[x] = min(dp[x], take); // @13
            }
        }
        return dp[amount] == inf ? -1 : dp[amount]; // @16
    }
};
%%
auto coins = in.ints();
int amount = in.range(in.num(), 0, 60);
in.check(coins.size() <= 10 && set<int>(coins.begin(), coins.end()).size() == coins.size(), "硬币面额不超过 10 种且互不相同");
for (int c : coins) in.check(c > 0, "硬币面额必须是正整数");
return s.coinChange(coins, amount);
