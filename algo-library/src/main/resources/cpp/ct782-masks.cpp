class Solution {
public:
    int numberOfPatterns(int m, int n) { // @5
        int total = 0; // @6
        vector<int> counts(10); // @7
        vector<vector<int>> dp(512, vector<int>(9)); // @8
        for (int u = 0; u < 9; ++u) { // @9
            dp[1 << u][u] = 1; // @10
        }
        for (int mask = 1; mask < 512; ++mask) { // @12
            int size = popcount((unsigned)mask); // @13
            if (size <= n) { // @14
                for (int u = 0; u < 9; ++u) { // @15
                    if (dp[mask][u] > 0) { // @16
                        counts[size] += dp[mask][u]; // @17
                        for (int v = 0; v < 9; ++v) { // @18
                            if (size < n && (mask & (1 << v)) == 0) { // @19
                                int row = u / 3 + v / 3; // @20
                                int col = u % 3 + v % 3; // @21
                                int mid = (row / 2) * 3 + col / 2; // @22
                                if (row % 2 != 0 || col % 2 != 0 || (mask & (1 << mid)) != 0) { // @23
                                    dp[mask | (1 << v)][v] += dp[mask][u]; // @24
                                }
                            }
                        }
                    }
                }
            }
        }
        for (int length = m; length < n + 1; ++length) { // @32
            total += counts[length]; // @33
        }
        return total; // @35
    }
};
%%
int m=in.range(in.num(),1,9);
int n=in.range(in.num(),1,9);
in.check(m <= n,"长度区间无效。");
return s.numberOfPatterns(m,n);
