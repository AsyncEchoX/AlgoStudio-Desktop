class Solution {
public:
    int maxProfit(vector<int>& prices) { // @5
        int profit = 0; // @6
        for (int i = 1; i < int(prices.size()); i++) { // @7
            int gain = prices[i] - prices[i - 1]; // @8
            if (gain > 0) { // @9
                profit += gain; // @10
            }
        }
        return profit; // @13
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 60, "请输入 0～60 个整数");
for (int x : a) in.range(x, 0, 10000000);
return s.maxProfit(a);
