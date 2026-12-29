class Solution {
public:
    vector<vector<int>> matrixBlockSum(const vector<vector<int>>& mat, int k) { // @5
        int m = int(mat.size()); // @6
        int n = int(mat[0].size()); // @7
        vector<vector<int>> ans(m, vector<int>(n)); // @8
        vector<vector<int>> row(m, vector<int>(n)); // @9
        for (int i = 0; i < m; ++i) { // @10
            int value = 0; // @11
            for (int j = 0; j < min(k, n); ++j) { // @12
                value += mat[i][j]; // @13
            }
            for (int j = 0; j < n; ++j) { // @15
                if (j + k < n) { // @16
                    value += mat[i][j + k]; // @17
                }
                if (j > k) { // @19
                    value -= mat[i][j - k - 1]; // @20
                }
                row[i][j] = value; // @22
            }
        }
        for (int j = 0; j < n; ++j) { // @25
            int value = 0; // @26
            for (int i = 0; i < min(k, m); ++i) { // @27
                value += row[i][j]; // @28
            }
            for (int i = 0; i < m; ++i) { // @30
                if (i + k < m) { // @31
                    value += row[i + k][j]; // @32
                }
                if (i > k) { // @34
                    value -= row[i - k - 1][j]; // @35
                }
                ans[i][j] = value; // @37
            }
        }
        return ans; // @40
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,16);
in.range(int(a[0].size()),1,16);
for(const auto& row:a) for(int v:row) in.range(v,1,100);
int k=in.range(in.num(),1,100);
return s.matrixBlockSum(a, k);
