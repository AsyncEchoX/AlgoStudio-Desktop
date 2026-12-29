class Solution {
public:
    int minDays(vector<int>& bloom, int m, int k) { // @5
        int n = int(bloom.size()); // @6
        if (m * k > n) { // @7
            return -1; // @8
        }
        vector<vector<int>> dp(n + 1, vector<int>(m + 1)); // @10
        for (int j = 1; j < m + 1; ++j) { // @11
            dp[0][j] = 1001; // @12
        }
        for (int i = 1; i < n + 1; ++i) { // @14
            int latest = 0; // @15
            if (i >= k) { // @16
                for (int p = i - k; p < i; ++p) { // @17
                    latest = max(latest, bloom[p]); // @18
                }
            }
            for (int j = 1; j < m + 1; ++j) { // @21
                dp[i][j] = dp[i - 1][j]; // @22
                if (i >= k) { // @23
                    int take = max(latest, dp[i - k][j - 1]); // @24
                    dp[i][j] = min(dp[i][j], take); // @25
                }
            }
        }
        return dp[n][m]; // @29
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=18,"数据尺寸无效。");
for(int x:a) in.range(x,1,1000);
int m=in.range(in.num(),1,18);
int k=in.range(in.num(),1,18);
return s.minDays(a,m,k);
