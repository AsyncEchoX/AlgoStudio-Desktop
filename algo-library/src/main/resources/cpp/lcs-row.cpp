class Solution {
public:
    int longestCommonSubsequence(const u16string& a, const u16string& b) { // @5
        const auto& x = a.size() >= b.size() ? a : b; // @6
        const auto& y = a.size() >= b.size() ? b : a; // @7
        int n = int(y.size()); // @8
        vector<int> dp(n+1); // @9
        for (int i = 1; i <= int(x.size()); i++) { // @10
            int diag = dp[0]; // @11
            for (int j = 1; j <= n; j++) { // @12
                int up = dp[j]; // @13
                bool same = x[i-1] == y[j-1]; // @14
                dp[j] = same ? diag + 1 : max(up, dp[j-1]); // @15
                diag = up; // @16
            }
        }
        return dp[n]; // @19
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
