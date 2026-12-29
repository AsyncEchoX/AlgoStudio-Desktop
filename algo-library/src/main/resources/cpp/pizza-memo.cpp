class Solution {
public:
    int ways(vector<vector<char>>& pizza, int k) { // @5
        int m = int(pizza.size()); // @6
        int n = int(pizza[0].size()); // @7
        vector<vector<int>> apples = vector<vector<int>>(m + 1, vector<int>(n + 1)); // @8
        for (int i = m - 1; i > -1; --i) { // @9
            for (int j = n - 1; j > -1; --j) { // @10
                apples[i][j] = apples[i + 1][j] + apples[i][j + 1] - apples[i + 1][j + 1]; // @11
                if (pizza[i][j] == 'A') { // @12
                    apples[i][j] += 1; // @13
                }
            }
        }
        vector<vector<int>> memo = vector<vector<int>>((k + 1) * m, vector<int>(n)); // @17
        for (int r = 0; r < int(memo.size()); ++r) { // @18
            fill(memo[r].begin(), memo[r].end(), -1); // @19
        }
        int total = cutWays(apples, 0, 0, k, memo); // @21
        return total; // @22
    }

    int cutWays(vector<vector<int>>& apples, int i, int j, int parts, vector<vector<int>>& memo) { // @25
        if (apples[i][j] < parts) { // @26
            return 0; // @27
        }
        if (parts == 1) { // @29
            return 1; // @30
        }
        int m = int(apples.size()) - 1; // @32
        int n = int(apples[0].size()) - 1; // @33
        int indexRow = parts * m + i; // @34
        if (memo[indexRow][j] >= 0) { // @35
            return memo[indexRow][j]; // @36
        }
        int total = 0; // @38
        for (int r = i + 1; r < m; ++r) { // @39
            if (apples[i][j] > apples[r][j]) { // @40
                int waysBelow = cutWays(apples, r, j, parts - 1, memo); // @41
                total = (total + waysBelow) % 1000000007; // @42
            }
        }
        for (int c = j + 1; c < n; ++c) { // @45
            if (apples[i][j] > apples[i][c]) { // @46
                int waysRight = cutWays(apples, i, c, parts - 1, memo); // @47
                total = (total + waysRight) % 1000000007; // @48
            }
        }
        memo[indexRow][j] = total; // @51
        return total; // @52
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
