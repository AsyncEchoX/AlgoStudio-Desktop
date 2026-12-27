class Solution {
public:
    u16string longestPalindrome(const u16string& s) { // @5 相同长度的回文串优先选择最左侧的一个
        int n = int(s.size()); // @6
        vector<vector<char>> dp(n, vector<char>(n, false)); // @7
        int start = 0, best = 0; // @8
        for (int len = 1; len <= n; ++len) { // @9
            for (int i = 0; i + len <= n; ++i) { // @10
                int j = i + len - 1; // @11
                bool same = s[i] == s[j]; // @12
                dp[i][j] = same && (len <= 2 || dp[i+1][j-1]); // @13
                if (dp[i][j] && len > best) { // @14
                    best = len; // @15
                    start = i; // @16
                }
            }
        }
        return s.substr(start, best); // @20 从 start 起截取 best 个 UTF-16 单元
    }
};
%%
auto text = in.text();
in.check(text.size() <= 18, "字符串最多 18 个字符");
for (char16_t ch : text) in.check(ch < 0xD800 || ch > 0xDFFF, "请使用单 UTF-16 单元字符");
return s.longestPalindrome(text);
