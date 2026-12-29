class Solution {
public:
    vector<vector<int>> multiply(vector<vector<int>>& a, vector<vector<int>>& bmat) { // @5
        int m = int(a.size()); // @6
        int k = int(bmat.size()); // @7
        int n = int(bmat[0].size()); // @8
        vector<vector<int>> columns = vector<vector<int>>(); // @9
        for (int x = 0; x < k; ++x) { // @10
            columns.push_back(vector<int>()); // @11
            for (int j = 0; j < n; ++j) { // @12
                if (bmat[x][j] != 0) { // @13
                    columns[x].push_back(j); // @14
                }
            }
        }
        vector<vector<int>> result = vector<vector<int>>(m, vector<int>(n)); // @18
        for (int i = 0; i < m; ++i) { // @19
            for (int h = 0; h < k; ++h) { // @20
                if (a[i][h] == 0) { // @21
                    continue; // @22
                }
                for (int col : columns[h]) { // @24
                    result[i][col] += a[i][h] * bmat[h][col]; // @25
                }
            }
        }
        return result; // @29
    }
};
%%
auto a = in.grid();
auto bmat = in.grid();
in.check(1 <= int(a.size()) && int(a.size()) <= 7, "矩阵行数超出范围。"s);
for (const auto& rowCheck : a) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 7, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(-100 <= cell && cell <= 100, "请检查矩阵中的值。"s);
    }
}
in.check(1 <= int(bmat.size()) && int(bmat.size()) <= 7, "矩阵行数超出范围。"s);
for (const auto& rowCheck : bmat) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 7, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(-100 <= cell && cell <= 100, "请检查矩阵中的值。"s);
    }
}
in.check(int(a[0].size()) == int(bmat.size()), "A 的列数必须等于 B 的行数。"s);
return s.multiply(a, bmat);
