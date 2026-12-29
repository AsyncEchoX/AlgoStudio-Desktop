class Solution {
public:
    vector<int> findDiagonalOrder(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        int i = 0; // @8
        int j = 0; // @9
        bool up = true; // @10
        vector<int> ans = vector<int>(m * n); // @11
        for (int p = 0; p < m * n; ++p) { // @12
            ans[p] = grid[i][j]; // @13
            if (p + 1 == m * n) { // @14
                break; // @15
            }
            if (up) { // @17
                if (j == n - 1) { // @18
                    i += 1; // @19
                    up = false; // @20
                } else { // @21
                    if (i == 0) { // @22
                        j += 1; // @23
                        up = false; // @24
                    } else { // @25
                        i -= 1; // @26
                        j += 1; // @27
                    }
                }
            } else { // @30
                if (i == m - 1) { // @31
                    j += 1; // @32
                    up = true; // @33
                } else { // @34
                    if (j == 0) { // @35
                        i += 1; // @36
                        up = true; // @37
                    } else { // @38
                        i += 1; // @39
                        j -= 1; // @40
                    }
                }
            }
        }
        return ans; // @45
    }
};
%%
auto grid = in.grid();
in.check(1 <= int(grid.size()) && int(grid.size()) <= 8, "矩阵行数超出范围。"s);
for (const auto& rowCheck : grid) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 8, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(-1000 <= cell && cell <= 1000, "请检查矩阵中的值。"s);
    }
}
return s.findDiagonalOrder(grid);
