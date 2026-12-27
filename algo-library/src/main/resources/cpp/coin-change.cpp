class Solution {
public:
    int coinChange(const vector<int>& coins, int amount) { // @5
        int inf = amount + 1; // @6
        vector<int> dp(amount + 1); // @7
        vector<int> last(amount + 1); // @8
        fill(dp.begin(), dp.end(), inf); // @9
        dp[0] = 0; // @10
        for (int a = 1; a <= amount; ++a) { // @11
            for (int i = 0; i < int(coins.size()); ++i) { // @12
                int c = coins[i]; // @13
                if (c > a) { // @14
                    continue; // @15
                }
                if (dp[a - c] == inf) { // @17
                    continue; // @18
                }
                int candidate = dp[a - c] + 1; // @20
                if (candidate < dp[a]) { // @21
                    dp[a] = candidate; // @22
                    last[a] = c; // @23
                }
            }
        }
        if (dp[amount] == inf) { // @27
            return -1; // @28
        }
        vector<int> plan; // @30
        for (int a = amount; a > 0; a -= last[a]) { // @31
            plan.push_back(last[a]); // @32
        }
        return dp[amount]; // @34
    }
};
%%
auto coins = in.ints();
int amount = in.range(in.num(), 0, 60);
in.check(coins.size() <= 10 && set<int>(coins.begin(), coins.end()).size() == coins.size(), "硬币面额不超过 10 种且互不相同");
for (int c : coins) in.check(c > 0, "硬币面额必须是正整数");
return s.coinChange(coins, amount);
