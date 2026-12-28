class Solution {
public:
    int maximalSquare(vector<vector<char>>& a) { // @5
        int m = int(a.size()), n = m == 0 ? 0 : int(a[0].size()); // @6
        int best = 0; // @7
        vector<vector<int>> dp(m + 1, vector<int>(n + 1)); // @8
        for (int i = 1; i <= m; i++) { // @9
            for (int j = 1; j <= n; j++) { // @10
                if (a[i - 1][j - 1] == '1') { // @11
                    int near = min(dp[i - 1][j], dp[i][j - 1]); // @12
                    dp[i][j] = 1 + min(near, dp[i - 1][j - 1]); // @13
                    if (dp[i][j] > best) { // @14
                        best = dp[i][j]; // @15
                    }
                }
            }
        }
        return best * best; // @20
    }
};
%%
auto a=in.chars();
in.check(a.size()<=16,"最多 16 行");
for(auto& row:a) in.check(row.size()<=16 && all_of(row.begin(),row.end(),[](char x){ return x=='0'||x=='1'; }),"只接受 0 和 1");
return s.maximalSquare(a);
