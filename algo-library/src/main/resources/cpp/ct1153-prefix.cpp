class Solution {
public:
    vector<vector<int>> matrixBlockSum(const vector<vector<int>>& mat, int k) { // @5
        int m = int(mat.size()); // @6
        int n = int(mat[0].size()); // @7
        vector<vector<int>> ans(m, vector<int>(n)); // @8
        vector<vector<int>> sum(m + 1, vector<int>(n + 1)); // @9
        for (int i = 1; i <= m; ++i) { // @10
            for (int j = 1; j <= n; ++j) { // @11
                sum[i][j] = mat[i - 1][j - 1] + sum[i - 1][j] + sum[i][j - 1] - sum[i - 1][j - 1]; // @12
            }
        }
        for (int i = 0; i < m; ++i) { // @15
            int top = max(0, i - k); // @16
            int bottom = min(m, i + k + 1); // @17
            for (int j = 0; j < n; ++j) { // @18
                int left = max(0, j - k); // @19
                int right = min(n, j + k + 1); // @20
                ans[i][j] = sum[bottom][right] - sum[top][right] - sum[bottom][left] + sum[top][left]; // @21
            }
        }
        return ans; // @24
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,16);
in.range(int(a[0].size()),1,16);
for(const auto& row:a) for(int v:row) in.range(v,1,100);
int k=in.range(in.num(),1,100);
return s.matrixBlockSum(a, k);
