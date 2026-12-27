class Solution {
public:
    void setZeroes(vector<vector<int>>& matrix) { // @5 按引用接收矩阵，直接在原表上修改
        if (matrix.empty() || matrix[0].empty()) { // @6
            return; // @7
        }
        int m = int(matrix.size()), n = int(matrix[0].size()); // @9
        bool rowZero = false, colZero = false; // @10
        for (int j = 0; j < n; ++j) { // @11
            rowZero |= matrix[0][j] == 0; // @12
        }
        for (int i = 0; i < m; ++i) { // @14
            colZero |= matrix[i][0] == 0; // @15
        }
        for (int i = 1; i < m; ++i) { // @17
            for (int j = 1; j < n; ++j) { // @18
                if (matrix[i][j] == 0) { // @19
                    matrix[i][0] = 0; // @20
                    matrix[0][j] = 0; // @21
                }
            }
        }
        for (int i = 1; i < m; ++i) { // @25
            for (int j = 1; j < n; ++j) { // @26
                if (matrix[i][0] == 0 || matrix[0][j] == 0) { // @27
                    matrix[i][j] = 0; // @28
                }
            }
        }
        if (rowZero) { // @32
            fill(matrix[0].begin(), matrix[0].end(), 0); // @33
        }
        if (colZero) { // @35
            for (int i = 0; i < m; ++i) { // @36
                matrix[i][0] = 0; // @37
            }
        }
        return; // @40
    }
};
%%
auto matrix = in.grid();
in.check(matrix.size() <= 16 && (matrix.empty() || matrix[0].size() <= 16), "矩阵最多 16 行、16 列");
s.setZeroes(matrix);
return matrix;
