class Solution {
public:
    int ways(vector<vector<char>>& pizza, int k) { // @5
        int m = int(pizza.size()); // @6
        int n = int(pizza[0].size()); // @7
        int mod = 1000000007; // @8
        vector<vector<int>> firstRow = vector<vector<int>>(m + 1, vector<int>(n + 1)); // @9
        vector<vector<int>> firstCol = vector<vector<int>>(m + 1, vector<int>(n + 1)); // @10
        vector<vector<int>> dp = vector<vector<int>>(m, vector<int>(n)); // @11
        for (int i = m - 1; i > -1; --i) { // @12
            for (int j = n - 1; j > -1; --j) { // @13
                if (pizza[i][j] == 'A' || firstRow[i][j + 1] == i + 1) { // @14
                    firstRow[i][j] = i + 1; // @15
                } else { // @16
                    firstRow[i][j] = firstRow[i + 1][j]; // @17
                }
                if (pizza[i][j] == 'A' || firstCol[i + 1][j] == j + 1) { // @19
                    firstCol[i][j] = j + 1; // @20
                } else { // @21
                    firstCol[i][j] = firstCol[i][j + 1]; // @22
                }
                if (firstRow[i][j] > 0) { // @24
                    dp[i][j] = 1; // @25
                }
            }
        }
        for (int parts = 2; parts < k + 1; ++parts) { // @29
            vector<vector<int>> down = vector<vector<int>>(m + 1, vector<int>(n + 1)); // @30
            vector<vector<int>> across = vector<vector<int>>(m + 1, vector<int>(n + 1)); // @31
            for (int i = m - 1; i > -1; --i) { // @32
                for (int j = n - 1; j > -1; --j) { // @33
                    down[i][j] = (down[i + 1][j] + dp[i][j]) % mod; // @34
                    across[i][j] = (across[i][j + 1] + dp[i][j]) % mod; // @35
                }
            }
            for (int i = 0; i < m; ++i) { // @38
                for (int j = 0; j < n; ++j) { // @39
                    int r = firstRow[i][j]; // @40
                    int c = firstCol[i][j]; // @41
                    if (r > 0) { // @42
                        dp[i][j] = (down[r][j] + across[i][c]) % mod; // @43
                    }
                }
            }
        }
        return dp[0][0]; // @48
    }
};
%%
auto pizza = in.chars();
auto k = in.num();
in.check(1 <= k && k <= 7, "k 取值为 1 至 7。"s);
in.check(1 <= int(pizza.size()) && int(pizza.size()) <= 7, "行数应为 1 至 7。"s);
for (const auto& rowIn : pizza) {
    in.check(1 <= int(rowIn.size()) && int(rowIn.size()) <= 7, "每行最多 7 格。"s);
    for (char chIn : rowIn) {
        in.check(chIn == 'A' || chIn == '.', "每格只允许 A 或点号。"s);
    }
}
return s.ways(pizza, k);
