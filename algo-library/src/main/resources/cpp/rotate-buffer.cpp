class Solution {
public:
    void rotate(vector<vector<int>>& a) { // @5
        int n = int(a.size()); // @6
        vector<vector<int>> b(n, vector<int>(n)); // @7
        for (int r = 0; r < n; r++) { // @8
            for (int c = 0; c < n; c++) { // @9
                b[c][n - 1 - r] = a[r][c]; // @10
            }
        }
        for (int r = 0; r < n; r++) { // @13
            for (int c = 0; c < n; c++) { // @14
                a[r][c] = b[r][c]; // @15
            }
        }
        return; // @18
    }
};
%%
auto a = in.grid();
in.check(a.size() <= 16 && (a.empty() || a.size() == a[0].size()), "顺时针原地旋转需要不超过 16 阶的方阵");
s.rotate(a);
return a;
