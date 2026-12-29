class Solution {
public:
    int maxSideLength(const vector<vector<int>>& mat, int threshold) { // @5
        int m = int(mat.size()); // @6
        int n = int(mat[0].size()); // @7
        vector<vector<int>> sum(m + 1, vector<int>(n + 1)); // @8
        int best = 0; // @9
        for (int i = 1; i <= m; ++i) { // @10
            for (int j = 1; j <= n; ++j) { // @11
                sum[i][j] = mat[i - 1][j - 1] + sum[i - 1][j] + sum[i][j - 1] - sum[i - 1][j - 1]; // @12
                int side = best + 1; // @13
                if (side <= i && side <= j) { // @14
                    int value = sum[i][j] - sum[i - side][j] - sum[i][j - side] + sum[i - side][j - side]; // @15
                    if (value <= threshold) { // @16
                        best = side; // @17
                    }
                }
            }
        }
        return best; // @22
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,16);
in.range(int(a[0].size()),1,16);
for(const auto& row:a) for(int v:row) in.range(v,0,10000);
int k=in.range(in.num(),0,100000);
return s.maxSideLength(a, k);
