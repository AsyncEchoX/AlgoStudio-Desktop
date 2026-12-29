class Solution {
public:
    int matrixScore(const vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        int size = 1 << m; // @8
        int best = 0; // @9
        for (int mask = 0; mask < size; ++mask) { // @10
            int score = 0; // @11
            for (int j = 0; j < n; ++j) { // @12
                int ones = 0; // @13
                for (int i = 0; i < m; ++i) { // @14
                    int flip = (mask >> i) & 1; // @15
                    ones += grid[i][j] ^ flip; // @16
                }
                int weight = 1 << (n - 1 - j); // @18
                score += max(ones, m - ones) * weight; // @19
            }
            best = max(best, score); // @21
        }
        return best; // @23
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,8);
in.range(int(a[0].size()),1,16);
for(const auto& row:a) for(int v:row) in.range(v,0,1);
return s.matrixScore(a);
