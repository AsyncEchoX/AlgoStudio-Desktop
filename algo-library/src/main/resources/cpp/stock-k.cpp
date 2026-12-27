class Solution {
public:
    int maxProfit(int k, const vector<int>& prices) { // @5
        vector<int> cash(k + 1, 0); // @6
        vector<int> hold(k + 1, INT_MIN / 2); // @7,8 初始没有可行的持仓方案，用足够小且可安全加价的哨兵标记
        for (int i = 0; i < int(prices.size()); ++i) { // @9
            int p = prices[i]; // @10
            for (int j = k; j >= 1; --j) { // @11
                cash[j] = max(cash[j], hold[j] + p); // @12
                hold[j] = max(hold[j], cash[j-1] - p); // @13
            }
        }
        return cash[k]; // @16
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 60, "请输入 0～60 个整数");
for (int x : a) in.range(x, 0, 10000000);
int k = in.range(in.num(), 0, 10);
return s.maxProfit(k, a);
