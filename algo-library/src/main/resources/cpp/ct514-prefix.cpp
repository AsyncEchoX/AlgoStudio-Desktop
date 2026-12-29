class Solution {
public:
    int distinctSubseqII(const string& s) { // @5
        int mod = 1000000007; // @6
        int n = int(s.size()); // @7
        vector<int> dp(n + 1); // @8
        vector<int> last(26); // @9
        dp[0] = 1; // @10
        for (int i = 1; i <= n; ++i) { // @11
            int c = s[i - 1] - 'a'; // @12
            dp[i] = 2 * dp[i - 1] % mod; // @13
            if (last[c] != 0) { // @14
                dp[i] = (dp[i] - dp[last[c] - 1] + mod) % mod; // @15
            }
            last[c] = i; // @17
        }
        return (dp[n] - 1 + mod) % mod; // @19
    }
};
%%
auto a = in.line();
in.check(int(a.size()) >= 1 && int(a.size()) <= 80, "请输入 1 至 80 个字母。");
for (char ch : a) in.check(ch >= 'a' && ch <= 'z', "仅允许小写英文字母。");
return s.distinctSubseqII(a);
