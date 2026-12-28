class Solution {
public:
    int maximalSquare(const vector<vector<char>>& a) { // @5
        int m = a.size(), n = m == 0 ? 0 : a[0].size(); // @6
        bool flip = n > m; // @7
        vector<int> dp(min(m, n) + 1); // @8
        int best = 0; // @9
        for (int i = 0; i < max(m, n); i++) { // @10
            int diag = 0; // @11
            for (int j = 1; j < int(dp.size()); j++) { // @12
                int r = flip ? j - 1 : i; // @13
                int c = flip ? i : j - 1; // @14
                int old = dp[j]; // @15
                if (a[r][c] == '1') { // @16
                    dp[j] = 1 + min(diag, min(old, dp[j - 1])); // @17
                } else { // @18
                    dp[j] = 0; // @19
                }
                best = max(best, dp[j]); // @21
                diag = old; // @22
            }
        }
        return best * best; // @25
    }
};
%%
auto a=in.chars();
in.check(a.size()<=16,"最多 16 行");
for(auto& row:a) in.check(row.size()<=16 && all_of(row.begin(),row.end(),[](char x){ return x=='0'||x=='1'; }),"只接受 0 和 1");
return s.maximalSquare(a);
