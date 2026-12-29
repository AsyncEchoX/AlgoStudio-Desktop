class Solution {
public:
    vector<int> cheapestJump(const vector<int>& coins, int maxJump) { // @5
        int n = int(coins.size()); // @6
        int inf = 1000000; // @7
        vector<int> dp(n); // @8
        vector<int> next(n); // @9
        for (int i = n - 1; i >= 0; --i) { // @10
            dp[i] = inf; // @11
            next[i] = n; // @12
            if (coins[i] >= 0) { // @13
                if (i == n - 1) { // @14
                    dp[i] = coins[i]; // @15
                }
                int end = min(n - 1, i + maxJump); // @17
                for (int j = i + 1; j <= end; ++j) { // @18
                    int cost = coins[i] + dp[j]; // @19
                    if (cost < dp[i]) { // @20
                        dp[i] = cost; // @21
                        next[i] = j; // @22
                    }
                }
            }
        }
        vector<int> ans; // @27
        if (dp[0] < inf) { // @28
            int i = 0; // @29
            while (i < n) { // @30
                ans.push_back(i + 1); // @31
                i = next[i]; // @32
            }
        }
        return ans; // @35
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,-1,100);
int b=in.range(in.num(),1,64);
in.check(a[0]>=0,"起点可通行。");
return s.cheapestJump(a, b);
