class Solution {
public:
    int maxProfit(const vector<int>& prices) { // @5
        if (prices.size() < 2) { // @6
            return 0; // @7
        }
        int low = prices[0], best = 0; // @9
        for (int i = 1; i < int(prices.size()); ++i) { // @10
            int profit = prices[i] - low; // @11
            best = max(best, profit); // @12
            low = min(low, prices[i]); // @13
        }
        return best; // @15
    }
};
%%
auto a = in.ints();
for (int x : a) in.check(x >= 0, "股价不能是负数");
return s.maxProfit(a);
