class Solution {
public:
    bool searchMatrix(const vector<vector<int>>& matrix, int target) { // @5
        int n = matrix.empty() ? 0 : int(matrix[0].size()); // @6
        int total = int(matrix.size()) * n; // @7
        int left = 0, right = total; // @8
        while (left < right) { // @9
            int mid = left + (right - left) / 2; // @10
            int r = mid / n, c = mid % n; // @11
            if (matrix[r][c] < target) { // @12
                left = mid + 1; // @13
            } else { // @14
                right = mid; // @15
            }
        }
        return left < total && matrix[left / n][left % n] == target; // @18
    }
};
%%
auto a = in.grid();
in.check(a.size() <= 16 && (a.empty() || (a[0].size() <= 16 && a.size()*a[0].size() <= 128)), "每维最多 16 格，总计最多 128 格");
for (int i = 0; i < int(a.size()); ++i) {
    in.check(is_sorted(a[i].begin(), a[i].end()), "同一行必须非递减");
    if (i > 0) in.check(a[i].front() > a[i-1].back(), "下一行首项必须大于上一行末项");
}
return s.searchMatrix(a, in.num());
