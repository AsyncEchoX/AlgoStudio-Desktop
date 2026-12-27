class Solution {
public:
    int longestCommonSubsequence(const u16string& a, const u16string& b) { // @5 两个输入均按 UTF-16 单元索引
        int m = int(a.size()), n = int(b.size()); // @6
        vector<vector<int>> dp(m + 1, vector<int>(n + 1, 0)); // @7 空前缀与任何前缀的公共子序列长度均为 0
        for (int i = 1; i <= m; ++i) { // @8
            for (int j = 1; j <= n; ++j) { // @9
                if (a[i-1] == b[j-1]) { // @10
                    dp[i][j] = dp[i-1][j-1] + 1; // @11
                } else { // @12
                    dp[i][j] = max(dp[i-1][j], dp[i][j-1]); // @13
                }
            }
        }
        u16string reversed; // @17 从末尾向前恢复公共字符
        int i = m, j = n; // @18
        while (i > 0 && j > 0) { // @19
            if (a[i-1] == b[j-1]) { // @20
                reversed.push_back(a[i-1]); // @21
                --i; --j; // @22
            } else if (dp[i-1][j] >= dp[i][j-1]) { // @23
                --i; // @24
            } else { // @25
                --j; // @26
            }
        }
        u16string sequence(reversed.rbegin(), reversed.rend()); // @29 用反向迭代器按正序构造一条最长公共子序列
        return dp[m][n]; // @30
    }
};
%%
auto a = in.text();
in.check(a.size() <= 15, "字符串最多 15 个字符");
for (char16_t ch : a) in.check(ch < 0xD800 || ch > 0xDFFF, "请使用单 UTF-16 单元字符");
auto b = in.text();
in.check(b.size() <= 15, "字符串最多 15 个字符");
for (char16_t ch : b) in.check(ch < 0xD800 || ch > 0xDFFF, "请使用单 UTF-16 单元字符");
return s.longestCommonSubsequence(a, b);
