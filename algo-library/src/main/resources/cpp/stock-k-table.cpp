class Solution {
public:
    int maxProfit(vector<int>& prices, int k) { // @5
        int n = int(prices.size()); // @6
        if (n == 0) { // @7
            return 0; // @8
        }
        vector<vector<int>> dp = vector<vector<int>>(k + 1, vector<int>(n)); // @10
        for (int trade = 1; trade < k + 1; ++trade) { // @11
            int balance = -prices[0]; // @12
            for (int day = 1; day < n; ++day) { // @13
                dp[trade][day] = std::max(dp[trade][day - 1], balance + prices[day]); // @14
                balance = std::max(balance, dp[trade - 1][day - 1] - prices[day]); // @15
            }
        }
        return dp[k][n - 1]; // @18
    }
};
%%
auto prices = in.ints();
auto k = in.num();
in.check(0 <= int(prices.size()) && int(prices.size()) <= 60, "prices 长度应在 0 到 60 之间。"s);
for (int item : prices) {
    in.check(0 <= item && item <= 10000000, "prices 每个值应在 0 至 10000000 之间。"s);
}
in.check(0 <= k && k <= 10, "k 取值为 0 至 10。"s);
return s.maxProfit(prices, k);
