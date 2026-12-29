class Solution {
public:
    bool searchMatrix(vector<vector<int>>& a, int target) { // @5
        int m = int(a.size()), n = m == 0 ? 0 : int(a[0].size()); // @6
        bool found = find(a, target, 0, m, 0, n); // @7
        return found; // @8
    }
    bool find(vector<vector<int>>& a, int x, int top, int bottom, int lo, int hi) { // @10
        if (top >= bottom || lo >= hi) { // @11
            return false; // @12
        }
        int mid = lo + (hi - lo) / 2; // @14
        int cut = top; // @15
        while (cut < bottom && a[cut][mid] < x) { // @16
            cut++; // @17
        }
        if (cut < bottom && a[cut][mid] == x) { // @19
            return true; // @20
        }
        bool upper = find(a, x, top, cut, mid + 1, hi); // @22
        bool answer = upper || find(a, x, cut, bottom, lo, mid); // @23
        return answer; // @24
    }
};
%%
auto a = in.grid();
in.check(a.size() <= 16 && (a.empty() || a[0].size() <= 16), "矩阵最多 16 行、16 列");
for (int i = 0; i < int(a.size()); ++i) for (int j = 0; j < int(a[i].size()); ++j)
    in.check((i == 0 || a[i-1][j] <= a[i][j]) && (j == 0 || a[i][j-1] <= a[i][j]), "矩阵每一行和每一列都必须非递减");
return s.searchMatrix(a, in.num());
