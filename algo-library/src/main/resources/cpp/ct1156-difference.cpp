class Solution {
public:
    int tallestBillboard(const vector<int>& rods) { // @5
        int n = int(rods.size()); // @6
        int sum = 0; // @7
        for (int i = 0; i < n; ++i) { // @8
            sum += rods[i]; // @9
        }
        vector<int> dp(sum + 1); // @11
        for (int d = 1; d <= sum; ++d) { // @12
            dp[d] = -1; // @13
        }
        int used = 0; // @15
        for (int i = 0; i < n; ++i) { // @16
            int x = rods[i]; // @17
            vector<int> next = dp; // @18
            for (int d = 0; d <= used; ++d) { // @19
                if (dp[d] >= 0) { // @20
                    next[d + x] = max(next[d + x], dp[d]); // @21
                    int gap = abs(d - x); // @22
                    int height = dp[d] + min(d, x); // @23
                    next[gap] = max(next[gap], height); // @24
                }
            }
            used += x; // @27
            dp = next; // @28
        }
        return dp[0]; // @30
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,14);
for(int z:a) in.range(z,1,1000);
in.check(accumulate(a.begin(),a.end(),0)<=5000,"总长度不超过五千。");
return s.tallestBillboard(a);
