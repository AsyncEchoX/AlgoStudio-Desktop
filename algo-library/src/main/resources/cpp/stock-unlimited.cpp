class Solution {
public:
    int maxProfit(const vector<int>& prices) { // @5
        if (prices.empty()) { // @6
            return 0; // @7
        }
        int cash = 0, hold = -prices[0]; // @9
        for (int i = 1; i < int(prices.size()); ++i) { // @10
            int p = prices[i]; // @11
            int nextCash = max(cash, hold + p); // @12
            int nextHold = max(hold, cash - p); // @13
            cash = nextCash; // @14
            hold = nextHold; // @15
        }
        return cash; // @17
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 60, "请输入 0～60 个整数");
for (int x : a) in.range(x, 0, 10000000);
return s.maxProfit(a);
