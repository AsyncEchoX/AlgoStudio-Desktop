class Solution {
public:
    int maxProductPath(const vector<vector<int>>& grid) { // @5
        int m = int(grid.size()), n = int(grid[0].size()); // @6
        vector<long long> lo(n), hi(n); // @7
        for (int i = 0; i < m; ++i) { // @8
            for (int j = 0; j < n; ++j) { // @9
                long long a = 1, b = 1; // @10
                if (i > 0) { // @11
                    a = lo[j]; // @12
                    b = hi[j]; // @13
                }
                if (j > 0) { // @15
                    a = i == 0 ? lo[j - 1] : min(a, lo[j - 1]); // @16
                    b = i == 0 ? hi[j - 1] : max(b, hi[j - 1]); // @17
                }
                long long x = a * grid[i][j], y = b * grid[i][j]; // @19
                lo[j] = min(x, y); // @20
                hi[j] = max(x, y); // @21
            }
        }
        long long best = hi[n - 1]; // @24
        return best < 0 ? -1 : int(best % 1000000007); // @25
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,6);
in.range(int(a[0].size()),1,6);
for(const auto& row:a) for(int v:row) in.range(v,-9,9);
return s.maxProductPath(a);
