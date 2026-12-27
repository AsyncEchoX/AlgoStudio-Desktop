class Solution {
public:
    int maxProfit(const vector<int>& prices, int fee) { // @5
        if (prices.empty()) { // @6
            return 0; // @7
        }
        int cash = 0, hold = -prices[0]; // @9
        for (int i = 1; i < int(prices.size()); ++i) { // @10
            int old = cash; // @11
            int sale = hold + prices[i] - fee; // @12
            cash = max(old, sale); // @13
            hold = max(hold, old - prices[i]); // @14
        }
        return cash; // @16
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 60, "请输入 0～60 个整数");
for (int x : a) in.range(x, 0, 10000000);
int fee = in.range(in.num(), 0, 10000000);
return s.maxProfit(a, fee);
