class Solution {
public:
    string encode(const string& s) { // @5
        int n = int(s.size()); // @6
        vector<vector<string>> dp(n + 1, vector<string>(n + 1)); // @7
        for (int width = 1; width <= n; ++width) { // @8
            for (int l = 0; l <= n - width; ++l) { // @9
                int r = l + width; // @10
                string best = s.substr(l, width); // @11
                for (int mid = l + 1; mid < r; ++mid) { // @12
                    string joined = dp[l][mid] + dp[mid][r]; // @13
                    if (int(joined.size()) < int(best.size())) { // @14
                        best = joined; // @15
                    }
                }
                for (int period = 1; period <= width / 2; ++period) { // @18
                    if (width % period == 0) { // @19
                        int j = l + period; // @20
                        while (j < r && s[j] == s[j - period]) { // @21
                            ++j; // @22
                        }
                        if (j == r) { // @24
                            int count = width / period; // @25
                            string repeated = to_string(count) + "[" + dp[l][l + period] + "]"; // @26
                            if (int(repeated.size()) < int(best.size())) { // @27
                                best = repeated; // @28
                            }
                        }
                    }
                }
                dp[l][r] = best; // @33
            }
        }
        return dp[0][n]; // @36
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,32);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
return s.encode(a);
