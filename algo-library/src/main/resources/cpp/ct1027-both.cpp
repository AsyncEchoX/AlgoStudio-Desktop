class Solution {
public:
    int countPalindromicSubsequences(const string& s) { // @5
        int n = int(s.size()); // @6
        int mod = 1000000007; // @7
        vector<vector<int>> dp(n, vector<int>(n)); // @8
        vector<int> next(n); // @9
        vector<int> prev(n); // @10
        vector<int> seen(4); // @11
        for (int i = 0; i < n; ++i) { // @12
            int x = s[i] - 'a'; // @13
            prev[i] = seen[x] - 1; // @14
            next[i] = n; // @15
            if (prev[i] >= 0) { // @16
                next[prev[i]] = i; // @17
            }
            seen[x] = i + 1; // @19
            dp[i][i] = 1; // @20
        }
        for (int span = 2; span <= n; ++span) { // @22
            for (int i = 0; i <= n - span; ++i) { // @23
                int j = i + span - 1; // @24
                long long value = 0; // @25
                if (s[i] != s[j]) { // @26
                    value = dp[i + 1][j] + dp[i][j - 1] - dp[i + 1][j - 1]; // @27
                } else { // @28
                    value = 2 * dp[i + 1][j - 1]; // @29
                    int lo = next[i]; // @30
                    int hi = prev[j]; // @31
                    if (lo > hi) { // @32
                        value += 2; // @33
                    } else { // @34
                        if (lo == hi) { // @35
                            ++value; // @36
                        } else { // @37
                            value -= dp[lo + 1][hi - 1]; // @38
                        }
                    }
                }
                dp[i][j] = int((value + mod) % mod); // @42
            }
        }
        return dp[0][n - 1]; // @45
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,96);
for(char ch:a) in.check(string("abcd").find(ch)!=string::npos,"请检查字符串字符。");
return s.countPalindromicSubsequences(a);
