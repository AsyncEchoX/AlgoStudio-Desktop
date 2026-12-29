class Solution {
public:
    int numSubmatrixSumTarget(vector<vector<int>>& matrix, int target) { // @5
        int m = int(matrix.size()); // @6
        int n = int(matrix[0].size()); // @7
        vector<vector<int>> prefix = vector<vector<int>>(m + 1, vector<int>(n + 1)); // @8
        for (int i = 0; i < m; ++i) { // @9
            for (int j = 0; j < n; ++j) { // @10
                prefix[i + 1][j + 1] = matrix[i][j] + prefix[i][j + 1] + prefix[i + 1][j] - prefix[i][j]; // @11
            }
        }
        int answer = 0; // @14
        for (int top = 0; top < m; ++top) { // @15
            for (int bottom = top + 1; bottom < m + 1; ++bottom) { // @16
                for (int left = 0; left < n; ++left) { // @17
                    for (int right = left + 1; right < n + 1; ++right) { // @18
                        int total = prefix[bottom][right] - prefix[top][right] - prefix[bottom][left] + prefix[top][left]; // @19
                        if (total == target) { // @20
                            answer += 1; // @21
                        }
                    }
                }
            }
        }
        return answer; // @27
    }
};
%%
auto matrix = in.grid();
auto target = in.num();
in.check(1 <= int(matrix.size()) && int(matrix.size()) <= 7, "矩阵行数超出范围。"s);
for (const auto& rowCheck : matrix) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 7, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(-1000 <= cell && cell <= 1000, "请检查矩阵中的值。"s);
    }
}
in.check(-100000 <= target && target <= 100000, "target 取值为 -100000 至 100000。"s);
return s.numSubmatrixSumTarget(matrix, target);
