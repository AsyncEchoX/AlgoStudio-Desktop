class Solution {
public:
    string shortestCommonSupersequence(const string& str1, const string& str2) { // @5
        int m = int(str1.size()); // @6
        int n = int(str2.size()); // @7
        vector<vector<int>> dp(m + 1, vector<int>(n + 1)); // @8
        for (int i = m; i >= 0; --i) { // @9
            for (int j = n; j >= 0; --j) { // @10
                if (i == m || j == n) { // @11
                    dp[i][j] = m - i + n - j; // @12
                } else { // @13
                    if (str1[i] == str2[j]) { // @14
                        dp[i][j] = 1 + dp[i + 1][j + 1]; // @15
                    } else { // @16
                        dp[i][j] = 1 + min(dp[i + 1][j], dp[i][j + 1]); // @17
                    }
                }
            }
        }
        string ans; // @22
        int i = 0; // @23
        int j = 0; // @24
        while (i < m && j < n) { // @25
            char a = str1[i]; // @26
            char b = str2[j]; // @27
            bool tie = dp[i + 1][j] == dp[i][j + 1]; // @28
            if (a == b || dp[i + 1][j] < dp[i][j + 1] || (tie && a < b)) { // @29
                ans.push_back(a); // @30
                ++i; // @31
                if (a == b) { // @32
                    ++j; // @33
                }
            } else { // @35
                ans.push_back(b); // @36
                ++j; // @37
            }
        }
        return ans + str1.substr(i) + str2.substr(j); // @40
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,12);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,12);
for(char ch:b) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
return s.shortestCommonSupersequence(a, b);
