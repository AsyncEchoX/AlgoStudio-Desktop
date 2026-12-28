class Solution {
public:
    int minDistance(const u16string& a, const u16string& b) { // @5
        const auto& x = a.size() >= b.size() ? a : b; // @6
        const auto& y = a.size() >= b.size() ? b : a; // @7
        int n = int(y.size()); // @8
        vector<int> dp(n+1); // @9
        for (int j = 0; j <= n; j++) dp[j] = j; // @10
        for (int i = 1; i <= int(x.size()); i++) { // @11
            int diag = dp[0]; // @12
            dp[0] = i; // @13
            for (int j = 1; j <= n; j++) { // @14
                int up = dp[j]; // @15
                bool same = x[i-1] == y[j-1]; // @16
                dp[j] = same ? diag : 1 + min(diag, min(up, dp[j-1])); // @17
                diag = up; // @18
            }
        }
        return dp[n]; // @21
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
