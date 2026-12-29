class Solution {
public:
    bool isScramble(const string& s1, const string& s2) { // @5
        int n = int(s1.size()); // @6
        vector<vector<int>> dp(n + 1, vector<int>(n * n)); // @7
        for (int i = 0; i < n; ++i) { // @8
            for (int j = 0; j < n; ++j) { // @9
                if (s1[i] == s2[j]) { // @10
                    dp[1][i * n + j] = 1; // @11
                }
            }
        }
        for (int w = 2; w <= n; ++w) { // @15
            for (int i = 0; i <= n - w; ++i) { // @16
                for (int j = 0; j <= n - w; ++j) { // @17
                    int key = i * n + j; // @18
                    for (int p = 1; p < w; ++p) { // @19
                        int q = w - p; // @20
                        bool same = dp[p][key] == 1 && dp[q][(i + p) * n + j + p] == 1; // @21
                        bool flip = dp[p][i * n + j + q] == 1 && dp[q][(i + p) * n + j] == 1; // @22
                        if (same || flip) { // @23
                            dp[w][key] = 1; // @24
                            break; // @25
                        }
                    }
                }
            }
        }
        return dp[n][0] == 1; // @31
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,7);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,7);
for(char ch:b) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
in.check(a.size()==b.size(),"两个字符串应等长。");
return s.isScramble(a, b);
