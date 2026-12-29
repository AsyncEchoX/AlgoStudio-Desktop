class Solution {
public:
    int numberOfWays(int numPeople) { // @5
        int mod = 1000000007; // @6
        vector<int> dp(numPeople + 1); // @7
        dp[0] = 1; // @8
        for (int i = 0; i < numPeople; ++i) { // @9
            vector<int> next(numPeople + 1); // @10
            for (int h = 0; h <= i; ++h) { // @11
                next[h + 1] = (next[h + 1] + dp[h]) % mod; // @12
                if (h > 0) { // @13
                    next[h - 1] = (next[h - 1] + dp[h]) % mod; // @14
                }
            }
            dp = next; // @17
        }
        return dp[0]; // @19
    }
};
%%
int a=in.range(in.num(),2,160);
in.check(a%2==0,"人数必须为偶数。");
return s.numberOfWays(a);
