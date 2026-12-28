class Solution {
public:
    int maxProfit(vector<int>& prices) { // @5
        int cash = 0, hold = INT_MIN; // @6
        for (int i = 0; i < int(prices.size()); i++) { // @7
            int p = prices[i]; // @8
            cash = max(cash, hold + p); // @9
            hold = max(hold, -p); // @10
        }
        return cash; // @12
    }
};
%%
auto a = in.ints();
for (int x : a) in.check(x >= 0, "股价不能是负数");
return s.maxProfit(a);
