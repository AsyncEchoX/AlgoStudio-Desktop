class Solution {
public:
    int minFallingPathSum(const vector<vector<int>>& grid) { // @5
        int n = int(grid.size()); // @6
        int inf = 1000000000; // @7
        vector<int> prev = grid[0]; // @8
        for (int i = 1; i < n; ++i) { // @9
            vector<int> left(n + 1); // @10
            vector<int> right(n + 1); // @11
            left[0] = inf; // @12
            right[n] = inf; // @13
            for (int j = 0; j < n; ++j) { // @14
                left[j + 1] = min(left[j], prev[j]); // @15
            }
            for (int j = n - 1; j >= 0; --j) { // @17
                right[j] = min(right[j + 1], prev[j]); // @18
            }
            for (int j = 0; j < n; ++j) { // @20
                int cost = min(left[j], right[j + 1]); // @21
                prev[j] = grid[i][j] + cost; // @22
            }
        }
        int best = prev[0]; // @25
        for (int j = 1; j < n; ++j) { // @26
            best = min(best, prev[j]); // @27
        }
        return best; // @29
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,24);
in.range(int(a[0].size()),1,24);
for(const auto& row:a) for(int v:row) in.range(v,-99,99);
in.check(a.size()==a[0].size(),"需要方阵。");
return s.minFallingPathSum(a);
