class Solution {
public:
    int countSquares(const vector<vector<int>>& matrix) { // @5
        int m = int(matrix.size()), n = int(matrix[0].size()); // @6
        int total = 0; // @7
        vector<vector<int>> prefix(m + 1, vector<int>(n + 1)); // @8
        for (int i = 1; i <= m; ++i) { // @9
            for (int j = 1; j <= n; ++j) { // @10
                prefix[i][j] = matrix[i - 1][j - 1] + prefix[i - 1][j] + prefix[i][j - 1] - prefix[i - 1][j - 1]; // @11
            }
        }
        for (int r = 0; r < m; ++r) { // @14
            for (int c = 0; c < n; ++c) { // @15
                for (int side = 1; r + side <= m && c + side <= n; ++side) { // @16
                    int x = r + side, y = c + side; // @17
                    int area = prefix[x][y] - prefix[r][y] - prefix[x][c] + prefix[r][c]; // @18
                    if (area != side * side) { // @19
                        break; // @20
                    }
                    ++total; // @22
                }
            }
        }
        return total; // @26
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,10);
in.range(int(a[0].size()),1,10);
for(const auto& row:a) for(int v:row) in.range(v,0,1);
return s.countSquares(a);
