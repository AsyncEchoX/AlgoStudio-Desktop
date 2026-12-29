class Solution {
public:
    int matrixScore(const vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        int score = 0; // @8
        for (int j = 0; j < n; ++j) { // @9
            int ones = 0; // @10
            for (int i = 0; i < m; ++i) { // @11
                if (grid[i][j] == grid[i][0]) { // @12
                    ++ones; // @13
                }
            }
            int take = max(ones, m - ones); // @16
            score = 2 * score + take; // @17
        }
        return score; // @19
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,8);
in.range(int(a[0].size()),1,16);
for(const auto& row:a) for(int v:row) in.range(v,0,1);
return s.matrixScore(a);
