class Solution {
public:
    int maxProfit(const vector<int>& prices) { // @5
        const int inf = INT_MIN / 2; // @6 用很小的值表示尚不可达的状态
        int hold = inf, sold = inf, rest = 0; // @7
        for (int i = 0; i < int(prices.size()); ++i) { // @8
            int p = prices[i]; // @9
            int nextHold = max(hold, rest - p); // @10
            int nextSold = hold == inf ? inf : hold + p; // @11
            int nextRest = max(rest, sold); // @12
            hold = nextHold; sold = nextSold; rest = nextRest; // @13
        }
        return max(sold, rest); // @15
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 60, "请输入 0～60 个整数");
for (int x : a) in.range(x, 0, 10000000);
return s.maxProfit(a);
