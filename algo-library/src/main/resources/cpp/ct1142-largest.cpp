class Solution {
public:
    int numOfArrays(int n, int m, int k) { // @5
        int mod = 1000000007; // @6
        vector<vector<long long>> dp(n + 1, vector<long long>(k + 1)); // @7
        dp[0][0] = 1; // @8
        for (int v = 1; v <= m; ++v) { // @9
            vector<long long> power(n + 1); // @10
            power[0] = 1; // @11
            for (int j = 1; j <= n; ++j) { // @12
                power[j] = power[j - 1] * v % mod; // @13
            }
            vector<vector<long long>> next(n + 1, vector<long long>(k + 1)); // @15
            next[0][0] = 1; // @16
            for (int size = 1; size <= n; ++size) { // @17
                for (int c = 1; c <= k; ++c) { // @18
                    long long count = dp[size][c]; // @19
                    for (int before = 0; before < size; ++before) { // @20
                        int after = size - 1 - before; // @21
                        count = (count + dp[before][c - 1] * power[after]) % mod; // @22
                    }
                    next[size][c] = count; // @24
                }
            }
            dp = next; // @27
        }
        return int(dp[n][k]); // @29
    }
};
%%
int a=in.range(in.num(),1,20);
int b=in.range(in.num(),1,20);
int c=in.range(in.num(),0,20);
in.range(c,0,a);
return s.numOfArrays(a, b, c);
