class Solution {
public:
    void swap(vector<vector<int>>& a, int r1, int c1, int r2, int c2) { // @5 按引用交换两个格子
        int old = a[r1][c1]; // @6
        a[r1][c1] = a[r2][c2]; // @7
        a[r2][c2] = old; // @8
    }

    void rotate(vector<vector<int>>& matrix) { // @11
        int n = int(matrix.size()); // @12
        for (int i = 0; i < n; ++i) { // @13
            for (int j = i + 1; j < n; ++j) { // @14
                swap(matrix, i, j, j, i); // @15
            }
        }
        for (int i = 0; i < n; ++i) { // @18
            for (int left = 0, right = n - 1; left < right; ++left, --right) { // @19
                swap(matrix, i, left, i, right); // @20
            }
        }
        return; // @23
    }
};
%%
auto a = in.grid();
in.check(a.size() <= 16 && (a.empty() || a.size() == a[0].size()), "顺时针原地旋转需要不超过 16 阶的方阵");
s.rotate(a);
return a;
