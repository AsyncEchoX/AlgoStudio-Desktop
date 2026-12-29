class Solution {
public:
    int minFallingPathSum(const vector<vector<int>>& matrix) { // @5
        int n = int(matrix.size()); // @6
        vector<int> below = matrix[n - 1]; // @7
        for (int i = n - 2; i >= 0; --i) { // @8
            vector<int> cur(n); // @9
            for (int j = 0; j < n; ++j) { // @10
                int cost = below[j]; // @11
                if (j > 0) { // @12
                    cost = min(cost, below[j - 1]); // @13
                }
                if (j + 1 < n) { // @15
                    cost = min(cost, below[j + 1]); // @16
                }
                cur[j] = matrix[i][j] + cost; // @18
            }
            below = cur; // @20
        }
        int best = below[0]; // @22
        for (int j = 1; j < n; ++j) { // @23
            best = min(best, below[j]); // @24
        }
        return best; // @26
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,16);
in.range(int(a[0].size()),1,16);
for(const auto& row:a) for(int v:row) in.range(v,-100,100);
in.check(a.size()==a[0].size(),"需要方阵。");
return s.minFallingPathSum(a);
