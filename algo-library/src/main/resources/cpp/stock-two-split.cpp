class Solution {
public:
    int maxProfit(vector<int>& prices) { // @5
        int n = int(prices.size()); // @6
        if (n == 0) { // @7
            return 0; // @8
        }
        vector<int> best = vector<int>(n); // @10
        int low = prices[0]; // @11
        for (int i = 1; i < n; ++i) { // @12
            low = std::min(low, prices[i]); // @13
            best[i] = std::max(best[i - 1], prices[i] - low); // @14
        }
        int high = prices[n - 1]; // @16
        int tail = 0; // @17
        int ans = 0; // @18
        for (int i = n - 1; i > -1; --i) { // @19
            high = std::max(high, prices[i]); // @20
            tail = std::max(tail, high - prices[i]); // @21
            ans = std::max(ans, best[i] + tail); // @22
        }
        return ans; // @24
    }
};
%%
auto prices = in.ints();
in.check(0 <= int(prices.size()) && int(prices.size()) <= 60, "prices 长度应在 0 到 60 之间。"s);
for (int item : prices) {
    in.check(0 <= item && item <= 10000000, "prices 每个值应在 0 至 10000000 之间。"s);
}
return s.maxProfit(prices);
