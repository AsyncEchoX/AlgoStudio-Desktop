class Solution {
public:
    vector<int> sumRegions(const vector<vector<int>>& matrix, const vector<vector<int>>& queries) { // @5
        int m = int(matrix.size()); // @6
        int n = int(matrix[0].size()); // @7
        int count = int(queries.size()); // @8
        vector<int> ans(count); // @9
        vector<vector<int>> prefix(m, vector<int>(n + 1)); // @10
        for (int i = 0; i < m; ++i) { // @11
            for (int j = 0; j < n; ++j) { // @12
                prefix[i][j + 1] = prefix[i][j] + matrix[i][j]; // @13
            }
        }
        for (int k = 0; k < count; ++k) { // @16
            int top = queries[k][0]; // @17
            int left = queries[k][1]; // @18
            int bottom = queries[k][2] + 1; // @19
            int right = queries[k][3] + 1; // @20
            for (int i = top; i < bottom; ++i) { // @21
                int strip = prefix[i][right] - prefix[i][left]; // @22
                ans[k] += strip; // @23
            }
        }
        return ans; // @26
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,12);
in.range(int(a[0].size()),1,12);
for(const auto& row:a) for(int v:row) in.range(v,-1000000,1000000);
auto q=in.grid();
in.range(int(q.size()),0,24);
for(const auto& x:q) in.check(x.size()==4 && 0<=x[0] && x[0]<=x[2] && x[2]<int(a.size()) && 0<=x[1] && x[1]<=x[3] && x[3]<int(a[0].size()),"请检查矩形查询的行列范围。");
return s.sumRegions(a,q);
