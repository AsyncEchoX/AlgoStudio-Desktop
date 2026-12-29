class Solution {
public:
    vector<vector<int>> multiply(vector<vector<int>>& a, vector<vector<int>>& bmat) { // @5
        int n = int(bmat[0].size()); // @6
        vector<vector<int>> result = vector<vector<int>>(int(a.size()), vector<int>(n)); // @7
        for (int i = 0; i < int(a.size()); ++i) { // @8
            for (int h = 0; h < int(bmat.size()); ++h) { // @9
                int factor = a[i][h]; // @10
                if (factor == 0) { // @11
                    continue; // @12
                }
                for (int j = 0; j < n; ++j) { // @14
                    result[i][j] += factor * bmat[h][j]; // @15
                }
            }
        }
        return result; // @19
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
