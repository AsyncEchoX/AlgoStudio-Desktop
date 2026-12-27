class Solution {
public:
    int maxValue(const vector<int>& weight, const vector<int>& value, int cap) { // @5
        int n = int(weight.size()); // @6
        vector<vector<int>> dp(n + 1, vector<int>(cap + 1, 0)); // @7 第 0 行表示不考虑任何物品
        for (int i = 1; i <= n; ++i) { // @8
            int w = weight[i - 1], v = value[i - 1]; // @9
            for (int c = 0; c <= cap; ++c) { // @10
                int skip = dp[i-1][c]; // @11
                if (w > c) { // @12
                    dp[i][c] = skip; // @13
                } else { // @14
                    int take = dp[i-1][c-w] + v; // @15
                    dp[i][c] = max(skip, take); // @16
                }
            }
        }
        vector<int> chosen; // @20
        int c = cap; // @21
        int i = n; // @22
        while (i > 0) { // @23
            if (dp[i][c] > dp[i-1][c]) { // @24
                chosen.push_back(i - 1); // @25
                c -= weight[i - 1]; // @26
            }
            --i; // @28
        }
        return dp[n][cap]; // @30
    }
};
%%
auto weight = in.ints();
auto value = in.ints();
int cap = in.range(in.num(), 0, 24);
in.check(weight.size() == value.size() && weight.size() <= 10, "重量和价值数组应等长，至多 10 项");
for (int w : weight) in.range(w, 1, 10000000);
for (int v : value) in.range(v, 0, 10000000);
return s.maxValue(weight, value, cap);
