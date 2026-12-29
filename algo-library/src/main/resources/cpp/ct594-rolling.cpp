class Solution {
public:
    int countSquares(const vector<vector<int>>& matrix) { // @5
        int m = int(matrix.size()), n = int(matrix[0].size()); // @6
        int total = 0; // @7
        vector<int> dp(n + 1); // @8
        for (int i = 0; i < m; ++i) { // @9
            int diagonal = 0; // @10
            for (int j = 1; j <= n; ++j) { // @11
                int above = dp[j]; // @12
                if (matrix[i][j - 1] == 0) { // @13
                    dp[j] = 0; // @14
                } else { // @15
                    dp[j] = 1 + min(diagonal, min(above, dp[j - 1])); // @16
                }
                total += dp[j]; // @18
                diagonal = above; // @19
            }
        }
        return total; // @22
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,10);
in.range(int(a[0].size()),1,10);
for(const auto& row:a) for(int v:row) in.range(v,0,1);
return s.countSquares(a);
