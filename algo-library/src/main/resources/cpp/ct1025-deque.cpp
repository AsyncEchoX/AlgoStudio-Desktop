class Solution {
public:
    vector<int> cheapestJump(const vector<int>& coins, int maxJump) { // @5
        int n = int(coins.size()); // @6
        int inf = 1000000; // @7
        vector<int> dp(n); // @8
        vector<int> next(n); // @9
        vector<int> q(n); // @10
        int head = 0; // @11
        int tail = 0; // @12
        for (int i = n - 1; i >= 0; --i) { // @13
            while (head < tail && q[head] > i + maxJump) { // @14
                ++head; // @15
            }
            dp[i] = inf; // @17
            next[i] = n; // @18
            if (coins[i] >= 0) { // @19
                if (i == n - 1) { // @20
                    dp[i] = coins[i]; // @21
                } else { // @22
                    if (head < tail) { // @23
                        next[i] = q[head]; // @24
                        dp[i] = coins[i] + dp[next[i]]; // @25
                    }
                }
            }
            if (dp[i] < inf) { // @29
                while (head < tail && dp[q[tail - 1]] >= dp[i]) { // @30
                    --tail; // @31
                }
                q[tail] = i; // @33
                ++tail; // @34
            }
        }
        vector<int> ans; // @37
        if (dp[0] < inf) { // @38
            int i = 0; // @39
            while (i < n) { // @40
                ans.push_back(i + 1); // @41
                i = next[i]; // @42
            }
        }
        return ans; // @45
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,-1,100);
int b=in.range(in.num(),1,64);
in.check(a[0]>=0,"起点可通行。");
return s.cheapestJump(a, b);
