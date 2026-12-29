class Solution {
public:
    int minSteps(int n) { // @5
        vector<int> dp(n + 1); // @6
        for (int i = 2; i <= n; ++i) { // @7
            dp[i] = i; // @8
        }
        for (int j = 2; j < n; ++j) { // @10
            for (int i = 2 * j; i <= n; i += j) { // @11
                int factor = i / j; // @12
                int candidate = dp[j] + factor; // @13
                if (candidate < dp[i]) { // @14
                    dp[i] = candidate; // @15
                }
            }
        }
        return dp[n]; // @19
    }
};
%%
int a=in.range(in.num(),1,1000);
return s.minSteps(a);
