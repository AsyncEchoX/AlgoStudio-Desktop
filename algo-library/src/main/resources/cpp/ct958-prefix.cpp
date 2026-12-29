class Solution {
public:
    optional<int> maxSumSubmatrix(vector<vector<int>>& grid, int k) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        int best = -1000000; // @8
        vector<vector<int>> pref(m + 1, vector<int>(n + 1)); // @9
        for (int i = 0; i < m; ++i) { // @10
            for (int j = 0; j < n; ++j) { // @11
                pref[i+1][j+1] = grid[i][j] + pref[i][j+1] + pref[i+1][j] - pref[i][j]; // @12
            }
        }
        for (int top = 0; top < m; ++top) { // @15
            for (int bottom = top + 1; bottom < m + 1; ++bottom) { // @16
                for (int left = 0; left < n; ++left) { // @17
                    for (int right = left + 1; right < n + 1; ++right) { // @18
                        int sum = pref[bottom][right] - pref[top][right] - pref[bottom][left] + pref[top][left]; // @19
                        if (sum <= k && sum > best) { // @20
                            best = sum; // @21
                        }
                    }
                }
            }
        }
        if (best == -1000000) { // @27
            return nullopt; // @28
        }
        return best; // @30
    }
};
%%
auto a=in.grid();
in.check(int(a.size()) > 0 && int(a.size()) <= 6 && int(a[0].size()) <= 6,"矩阵尺寸无效。");
for(auto& row:a)for(int x:row)in.range(x,-100,100);

int k=in.range(in.num(),-100000,100000);
auto result=s.maxSumSubmatrix(a,k);return result.has_value()?to_string(result.value()):string("null");
