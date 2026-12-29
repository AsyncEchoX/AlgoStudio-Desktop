class Solution {
public:
    int largest1BorderedSquare(const vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<vector<int>> zero(m + 1, vector<int>(n + 1)); // @8
        for (int i = 0; i < m; ++i) { // @9
            for (int j = 0; j < n; ++j) { // @10
                zero[i + 1][j + 1] = zero[i + 1][j] + zero[i][j + 1] - zero[i][j] + 1 - grid[i][j]; // @11
            }
        }
        int limit = min(m, n); // @14
        for (int side = limit; side > 0; --side) { // @15
            for (int i = 0; i <= m - side; ++i) { // @16
                for (int j = 0; j <= n - side; ++j) { // @17
                    int r = i + side; // @18
                    int c = j + side; // @19
                    int all = zero[r][c] - zero[i][c] - zero[r][j] + zero[i][j]; // @20
                    int inner = 0; // @21
                    if (side > 2) { // @22
                        inner = zero[r - 1][c - 1] - zero[i + 1][c - 1] - zero[r - 1][j + 1] + zero[i + 1][j + 1]; // @23
                    }
                    if (all == inner) { // @25
                        return side * side; // @26
                    }
                }
            }
        }
        return 0; // @31
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,16);
in.range(int(a[0].size()),1,16);
for(const auto& row:a) for(int v:row) in.range(v,0,1);
return s.largest1BorderedSquare(a);
