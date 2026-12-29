class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) { // @5
        int left = 0; // @6
        int right = int(matrix.size()); // @7
        while (left < right) { // @8
            int mid = (left + right) / 2; // @9
            if (matrix[mid][0] <= target) { // @10
                left = mid + 1; // @11
            } else { // @12
                right = mid; // @13
            }
        }
        if (left == 0) { // @16
            return false; // @17
        }
        int row = left - 1; // @19
        left = 0; // @20
        right = int(matrix[row].size()); // @21
        while (left < right) { // @22
            int mid = (left + right) / 2; // @23
            if (matrix[row][mid] < target) { // @24
                left = mid + 1; // @25
            } else { // @26
                right = mid; // @27
            }
        }
        return left < int(matrix[row].size()) && matrix[row][left] == target; // @30
    }
};
%%
auto matrix = in.grid();
auto target = in.num();
in.check(0 <= int(matrix.size()) && int(matrix.size()) <= 16, "矩阵行数超出范围。"s);
for (const auto& rowCheck : matrix) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 16, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(-2147483648LL <= cell && cell <= 2147483647, "请检查矩阵中的值。"s);
    }
}
return s.searchMatrix(matrix, target);
