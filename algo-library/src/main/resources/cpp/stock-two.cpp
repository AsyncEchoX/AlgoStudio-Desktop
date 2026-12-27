class Solution {
public:
    int maxProfit(const vector<int>& prices) { // @5
        if (prices.empty()) { // @6
            return 0; // @7
        }
        int buy1 = -prices[0], buy2 = -prices[0]; // @9
        int sell1 = 0, sell2 = 0; // @10
        for (int i = 1; i < int(prices.size()); ++i) { // @11
            int p = prices[i]; // @12
            sell2 = max(sell2, buy2 + p); // @13
            buy2 = max(buy2, sell1 - p); // @14
            sell1 = max(sell1, buy1 + p); // @15
            buy1 = max(buy1, -p); // @16
        }
        return sell2; // @18
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 60, "请输入 0～60 个整数");
for (int x : a) in.range(x, 0, 10000000);
return s.maxProfit(a);
