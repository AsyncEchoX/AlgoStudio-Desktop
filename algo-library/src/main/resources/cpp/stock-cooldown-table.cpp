class Solution {
public:
    int maxProfit(vector<int>& prices) { // @5
        int n = int(prices.size()); // @6
        if (n == 0) { // @7
            return 0; // @8
        }
        vector<int> cash = vector<int>(n); // @10
        vector<int> hold = vector<int>(n); // @11
        hold[0] = -prices[0]; // @12
        for (int i = 1; i < n; ++i) { // @13
            int available = i >= 2 ? cash[i - 2] : 0; // @14
            cash[i] = std::max(cash[i - 1], hold[i - 1] + prices[i]); // @15
            hold[i] = std::max(hold[i - 1], available - prices[i]); // @16
        }
        return cash[n - 1]; // @18
    }
};
%%
auto prices = in.ints();
in.check(0 <= int(prices.size()) && int(prices.size()) <= 60, "prices 长度应在 0 到 60 之间。"s);
for (int item : prices) {
    in.check(0 <= item && item <= 10000000, "prices 每个值应在 0 至 10000000 之间。"s);
}
return s.maxProfit(prices);
