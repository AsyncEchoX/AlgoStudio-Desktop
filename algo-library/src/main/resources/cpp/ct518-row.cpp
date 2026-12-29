class Solution {
public:
    int maxUncrossedLines(const vector<int>& a, const vector<int>& b) { // @5
        int n = int(b.size()); // @6
        vector<int> dp(n + 1); // @7
        for (int x : a) { // @8
            int diag = 0; // @9
            for (int j = 1; j <= n; j++) { // @10
                int above = dp[j]; // @11
                if (x == b[j - 1]) { // @12
                    dp[j] = diag + 1; // @13
                } else { // @14
                    dp[j] = max(above, dp[j - 1]); // @15
                }
                diag = above; // @17
            }
        }
        return dp[n]; // @20
    }
};
%%
auto a = in.ints();
auto b = in.ints();
for (const auto& v : {a, b}) {
    in.check(!v.empty() && v.size() <= 24, "每行须有 1 至 24 个数。");
    for (int x : v) in.check(x >= 1 && x <= 2000, "数字应介于 1 和 2000。");
}
return s.maxUncrossedLines(a, b);
