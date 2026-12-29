class Solution {
public:
    int maxProfit(vector<int>& prices) { // @5
        int best = 0; // @6
        for (int i = 0; i < int(prices.size()); i++) { // @7
            for (int j = i + 1; j < int(prices.size()); j++) { // @8
                int gain = prices[j] - prices[i]; // @9
                best = max(best, gain); // @10
            }
        }
        return best; // @13
    }
};
%%
auto a = in.ints();
for (int x : a) in.check(x >= 0, "股价不能是负数");
return s.maxProfit(a);
