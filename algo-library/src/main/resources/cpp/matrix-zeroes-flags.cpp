class Solution {
public:
    void setZeroes(vector<vector<int>>& matrix) { // @5
        if (int(matrix.size()) == 0) { // @6
            return; // @7
        }
        vector<bool> rows = vector<bool>(int(matrix.size())); // @9
        vector<bool> cols = vector<bool>(int(matrix[0].size())); // @10
        for (int i = 0; i < int(matrix.size()); ++i) { // @11
            for (int j = 0; j < int(matrix[i].size()); ++j) { // @12
                if (matrix[i][j] == 0) { // @13
                    rows[i] = true; // @14
                    cols[j] = true; // @15
                }
            }
        }
        for (int i = 0; i < int(matrix.size()); ++i) { // @19
            for (int j = 0; j < int(matrix[i].size()); ++j) { // @20
                if (bool(rows[i]) || bool(cols[j])) { // @21
                    matrix[i][j] = 0; // @22
                }
            }
        }
        return; // @26
    }
};
%%
auto matrix = in.grid();
in.check(0 <= int(matrix.size()) && int(matrix.size()) <= 16, "矩阵行数超出范围。"s);
for (const auto& rowCheck : matrix) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 16, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(-2147483648LL <= cell && cell <= 2147483647, "请检查矩阵中的值。"s);
    }
}
s.setZeroes(matrix); return matrix;
