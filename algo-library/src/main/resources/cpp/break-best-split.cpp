class Solution {
public:
    int integerBreak(int n) { // @5
        vector<int> dp = vector<int>(n + 1); // @6
        for (int i = 2; i < n + 1; ++i) { // @7
            for (int j = 1; j < i; ++j) { // @8
                int candidate = j * std::max(i - j, dp[i - j]); // @9
                dp[i] = std::max(dp[i], candidate); // @10
            }
        }
        return dp[n]; // @13
    }
};
%%
auto n = in.num();
in.check(2 <= n && n <= 58, "n 取值为 2 至 58。"s);
return s.integerBreak(n);
