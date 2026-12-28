class Solution {
public:
    bool searchMatrix(vector<vector<int>>& a, int target) { // @5
        int m = int(a.size()), n = m == 0 ? 0 : int(a[0].size()); // @6
        for (int r = 0; r < m; r++) { // @7
            int lo = 0, hi = n - 1; // @8
            while (lo <= hi) { // @9
                int mid = lo + (hi - lo) / 2; // @10
                if (a[r][mid] < target) { // @11
                    lo = mid + 1; // @12
                } else if (a[r][mid] > target) { // @13
                    hi = mid - 1; // @14
                } else { // @15
                    return true; // @16
                }
            }
        }
        return false; // @20
    }
};
%%
auto a = in.grid();
in.check(a.size() <= 16 && (a.empty() || a[0].size() <= 16), "矩阵最多 16 行、16 列");
for (int i = 0; i < int(a.size()); ++i) for (int j = 0; j < int(a[i].size()); ++j)
    in.check((i == 0 || a[i-1][j] <= a[i][j]) && (j == 0 || a[i][j-1] <= a[i][j]), "矩阵每一行和每一列都必须非递减");
return s.searchMatrix(a, in.num());
