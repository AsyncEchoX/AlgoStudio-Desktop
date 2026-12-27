class Solution {
public:
    bool searchMatrix(const vector<vector<int>>& matrix, int target) { // @5
        int m = int(matrix.size()), n = m == 0 ? 0 : int(matrix[0].size()); // @6
        int r = 0, c = n - 1; // @7
        while (r < m && c >= 0) { // @8
            int x = matrix[r][c]; // @9
            if (x == target) { // @10
                return true; // @11
            }
            if (x < target) { // @13
                ++r; // @14
            } else { // @15
                --c; // @16
            }
        }
        return false; // @19
    }
};
%%
auto a = in.grid();
in.check(a.size() <= 16 && (a.empty() || a[0].size() <= 16), "矩阵最多 16 行、16 列");
for (int i = 0; i < int(a.size()); ++i) for (int j = 0; j < int(a[i].size()); ++j)
    in.check((i == 0 || a[i-1][j] <= a[i][j]) && (j == 0 || a[i][j-1] <= a[i][j]), "矩阵每一行和每一列都必须非递减");
return s.searchMatrix(a, in.num());
