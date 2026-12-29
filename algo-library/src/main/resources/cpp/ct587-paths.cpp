class Solution {
public:
    int maxProductPath(const vector<vector<int>>& grid) { // @5
        int m = int(grid.size()), n = int(grid[0].size()); // @6
        int steps = m + n - 2; // @7
        long long best = -1; // @8
        for (int mask = 0; mask < (1 << steps); ++mask) { // @9
            if (popcount(unsigned(mask)) != m - 1) { // @10
                continue; // @11
            }
            int i = 0, j = 0; // @13
            long long product = grid[0][0]; // @14
            for (int k = 0; k < steps; ++k) { // @15
                if ((mask & (1 << k)) != 0) { // @16
                    ++i; // @17
                } else { // @18
                    ++j; // @19
                }
                product *= grid[i][j]; // @21
            }
            best = max(best, product); // @23
        }
        return best < 0 ? -1 : int(best % 1000000007); // @25
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,6);
in.range(int(a[0].size()),1,6);
for(const auto& row:a) for(int v:row) in.range(v,-9,9);
return s.maxProductPath(a);
