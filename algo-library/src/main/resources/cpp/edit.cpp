class Solution {
public:
    int minDistance(const u16string& a, const u16string& b) { // @5 每个 UTF-16 单元占一行或一列
        int m = int(a.size()), n = int(b.size()); // @6
        vector<vector<int>> dp(m + 1, vector<int>(n + 1, 0)); // @7
        for (int i = 1; i <= m; ++i) { // @8
            dp[i][0] = dp[i-1][0] + 1; // @9
        }
        for (int j = 1; j <= n; ++j) { // @11
            dp[0][j] = dp[0][j-1] + 1; // @12
        }
        for (int i = 1; i <= m; ++i) { // @14
            for (int j = 1; j <= n; ++j) { // @15
                if (a[i-1] == b[j-1]) { // @16
                    dp[i][j] = dp[i-1][j-1]; // @17
                } else { // @18
                    int del = dp[i-1][j] + 1; // @19
                    int ins = dp[i][j-1] + 1; // @20
                    int replace = dp[i-1][j-1] + 1; // @21
                    dp[i][j] = min({replace, del, ins}); // @22
                }
            }
        }
        auto alignment = restore(a, b, dp); // @26
        return dp[m][n]; // @27
    }
private:
    vector<u16string> restore(const u16string& a, const u16string& b, const vector<vector<int>>& dp) { // @30
        vector<u16string> steps; // @31
        int i = int(a.size()), j = int(b.size()); // @32
        while (i > 0 || j > 0) { // @33
            if (i > 0 && j > 0 && a[i-1] == b[j-1]) { // @34
                steps.push_back(u16string(u"保留 ") + a[i-1]); // @35
                --i; --j; // @36
            } else if (i > 0 && j > 0 && dp[i][j] == dp[i-1][j-1] + 1) { // @37
                steps.push_back(u16string(1, a[i-1]) + u"→" + b[j-1]); // @38 左上格加一，替换源串的当前字符
                --i; --j; // @39
            } else if (i > 0 && dp[i][j] == dp[i-1][j] + 1) { // @40
                steps.push_back(u16string(u"删 ") + a[i-1]); // @41
                --i; // @42
            } else { // @43
                steps.push_back(u16string(u"插 ") + b[j-1]); // @44
                --j; // @45
            }
        }
        reverse(steps.begin(), steps.end()); // @48
        return steps; // @49
    }
};
%%
auto a = in.text();
in.check(a.size() <= 15, "字符串最多 15 个字符");
for (char16_t ch : a) in.check(ch < 0xD800 || ch > 0xDFFF, "请使用单 UTF-16 单元字符");
auto b = in.text();
in.check(b.size() <= 15, "字符串最多 15 个字符");
for (char16_t ch : b) in.check(ch < 0xD800 || ch > 0xDFFF, "请使用单 UTF-16 单元字符");
return s.minDistance(a, b);
