class Solution {
public:
    int maxProfit(vector<int>& prices, int fee) { // @5
        if (int(prices.size()) == 0) { // @6
            return 0; // @7
        }
        int cost = prices[0] + fee; // @9
        int profit = 0; // @10
        for (int price : prices) { // @11
            if (price + fee < cost) { // @12
                cost = price + fee; // @13
            }
            if (price > cost) { // @15
                profit += price - cost; // @16
                cost = price; // @17
            }
        }
        return profit; // @20
    }
};
%%
auto prices = in.ints();
auto fee = in.num();
in.check(0 <= int(prices.size()) && int(prices.size()) <= 60, "prices 长度应在 0 到 60 之间。"s);
for (int item : prices) {
    in.check(0 <= item && item <= 10000000, "prices 每个值应在 0 至 10000000 之间。"s);
}
in.check(0 <= fee && fee <= 10000000, "fee 取值为 0 至 10000000。"s);
return s.maxProfit(prices, fee);
