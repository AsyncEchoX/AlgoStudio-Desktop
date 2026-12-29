class Solution {
public:
    int maxValue(const vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        int steps = m + n - 2; // @8
        int best = 0; // @9
        for (int mask = 0; mask < (1 << steps); ++mask) { // @10
            if (popcount(unsigned(mask)) == m - 1) { // @11
                int r = 0; // @12
                int c = 0; // @13
                int sum = grid[0][0]; // @14
                for (int k = 0; k < steps; ++k) { // @15
                    if ((mask & (1 << k)) != 0) { // @16
                        ++r; // @17
                    } else { // @18
                        ++c; // @19
                    }
                    sum += grid[r][c]; // @21
                }
                best = max(best, sum); // @23
            }
        }
        return best; // @26
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,6);
in.range(int(a[0].size()),1,6);
for(const auto& row:a) for(int v:row) in.range(v,1,1000);
return s.maxValue(a);
