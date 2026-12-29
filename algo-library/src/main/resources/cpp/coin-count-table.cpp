class Solution {
public:
    int change(vector<int>& coins, int amount) { // @5
        int n = int(coins.size()); // @6
        vector<vector<int>> dp = vector<vector<int>>(n + 1, vector<int>(amount + 1)); // @7
        dp[0][0] = 1; // @8
        for (int i = 1; i < n + 1; ++i) { // @9
            int coin = coins[i - 1]; // @10
            for (int value = 0; value < amount + 1; ++value) { // @11
                dp[i][value] = dp[i - 1][value]; // @12
                if (value >= coin) { // @13
                    dp[i][value] += dp[i][value - coin]; // @14
                }
            }
        }
        return dp[n][amount]; // @18
    }
};
%%
auto coins = in.ints();
auto amount = in.num();
in.check(0 <= int(coins.size()) && int(coins.size()) <= 10, "coins 长度应在 0 到 10 之间。"s);
for (int item : coins) {
    in.check(1 <= item && item <= 2147483647, "coins 每个值应在 1 至 2147483647 之间。"s);
}
in.check(0 <= amount && amount <= 60, "amount 取值为 0 至 60。"s);
return s.change(coins, amount);
