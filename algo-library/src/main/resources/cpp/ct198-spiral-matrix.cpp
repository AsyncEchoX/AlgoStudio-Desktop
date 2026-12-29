class Solution {
public:
    vector<int> spiralOrder(const vector<vector<int>>& matrix) { // @5
        vector<int> ans; // @6
        int top = 0, bottom = int(matrix.size()); // @7
        int left = 0, right = bottom == 0 ? 0 : int(matrix[0].size()); // @8
        while (top < bottom && left < right) { // @9
            for (int j = left; j < right; ++j) { // @10
                ans.push_back(matrix[top][j]); // @11
            }
            ++top; // @13
            for (int i = top; i < bottom; ++i) { // @14
                ans.push_back(matrix[i][right-1]); // @15
            }
            --right; // @17
            if (top >= bottom || left >= right) break; // @18
            for (int j = right - 1; j >= left; --j) { // @19
                ans.push_back(matrix[bottom-1][j]); // @20
            }
            --bottom; // @22
            for (int i = bottom - 1; i >= top; --i) { // @23
                ans.push_back(matrix[i][left]); // @24
            }
            ++left; // @26
        }
        return ans; // @28
    }
};
%%
auto matrix = in.grid();
in.check(matrix.size() <= 16 && (matrix.empty() || matrix[0].size() <= 16), "矩阵最多 16 行、16 列");
return s.spiralOrder(matrix);
