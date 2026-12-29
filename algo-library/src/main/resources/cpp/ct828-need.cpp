class Solution {
public:
    int profitableSchemes(int n, int minProfit, const vector<int>& group, const vector<int>& profit) { // @5
        int mod = 1000000007; // @6
        int m = int(group.size()); // @7
        vector<vector<int>> dp(n + 1, vector<int>(minProfit + 1)); // @8
        for (int u = 0; u <= n; ++u) { // @9
            dp[u][0] = 1; // @10
        }
        for (int i = 0; i < m; ++i) { // @12
            int cost = group[i]; // @13
            for (int u = n; u >= cost; --u) { // @14
                for (int p = 0; p <= minProfit; ++p) { // @15
                    int need = max(0, p - profit[i]); // @16
                    dp[u][p] = (dp[u][p] + dp[u - cost][need]) % mod; // @17
                }
            }
            int current = dp[n][minProfit]; // @20
        }
        return dp[n][minProfit]; // @22
    }
};
%%
int a=in.range(in.num(),1,100);
int b=in.range(in.num(),0,50);
auto c=in.ints(); in.range(int(c.size()),1,40);
for(int z:c) in.range(z,1,100);
auto d=in.ints(); in.range(int(d.size()),1,40);
for(int z:d) in.range(z,0,100);
in.check(c.size()==d.size(),"项目人数和利润应一一对应。");
return s.profitableSchemes(a, b, c, d);
