class Solution {
public:
    int numSubmat(const vector<vector<int>>& mat) { // @5
        int m = int(mat.size()); // @6
        int n = int(mat[0].size()); // @7
        int total = 0; // @8
        vector<vector<int>> width(m, vector<int>(n)); // @9
        for (int i = 0; i < m; ++i) { // @10
            int run = 0; // @11
            for (int j = 0; j < n; ++j) { // @12
                run = (run + 1) * mat[i][j]; // @13
                width[i][j] = run; // @14
                int limit = run; // @15
                for (int k = i; k >= 0; --k) { // @16
                    limit = min(limit, width[k][j]); // @17
                    total += limit; // @18
                }
            }
        }
        return total; // @22
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,20);
in.range(int(a[0].size()),1,20);
for(const auto& row:a) for(int v:row) in.range(v,0,1);
return s.numSubmat(a);
