class Solution {
public:
    int change(int amount, const vector<int>& coins) { // @5
        vector<int> dp(amount + 1, 0); // @6
        dp[0] = 1; // @7
        for (int i = 0; i < int(coins.size()); ++i) { // @8
            int c = coins[i]; // @9
            for (int a = c; a <= amount; ++a) { // @10
                dp[a] += dp[a - c]; // @11
            }
        }
        return dp[amount]; // @14
    }
};
%%
auto coins = in.ints();
int amount = in.range(in.num(), 0, 60);
in.check(coins.size() <= 10 && set<int>(coins.begin(), coins.end()).size() == coins.size(), "硬币面额不超过 10 种且互不相同");
for (int c : coins) in.check(c > 0, "硬币面额必须是正整数");
return s.change(amount, coins);
