class Solution {
public:
    int minFallingPathSum(const vector<vector<int>>& grid) { // @5
        int n = int(grid.size()); // @6
        int inf = 1000000000; // @7
        int first = 0; // @8
        int second = 0; // @9
        int at = -1; // @10
        for (int i = 0; i < n; ++i) { // @11
            int x = inf; // @12
            int y = inf; // @13
            int pos = -1; // @14
            for (int j = 0; j < n; ++j) { // @15
                int cost = j == at ? second : first; // @16
                cost += grid[i][j]; // @17
                if (cost < x) { // @18
                    y = x; // @19
                    x = cost; // @20
                    pos = j; // @21
                } else { // @22
                    y = min(y, cost); // @23
                }
            }
            first = x; // @26
            second = y; // @27
            at = pos; // @28
        }
        return first; // @30
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,24);
in.range(int(a[0].size()),1,24);
for(const auto& row:a) for(int v:row) in.range(v,-99,99);
in.check(a.size()==a[0].size(),"需要方阵。");
return s.minFallingPathSum(a);
