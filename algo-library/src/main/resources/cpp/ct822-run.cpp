class Solution {
public:
    int largest1BorderedSquare(const vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<vector<int>> west(m + 1, vector<int>(n + 1)); // @8
        vector<vector<int>> north(m + 1, vector<int>(n + 1)); // @9
        int best = 0; // @10
        for (int i = 1; i <= m; ++i) { // @11
            for (int j = 1; j <= n; ++j) { // @12
                if (grid[i - 1][j - 1] == 1) { // @13
                    west[i][j] = west[i][j - 1] + 1; // @14
                    north[i][j] = north[i - 1][j] + 1; // @15
                    int limit = min(west[i][j], north[i][j]); // @16
                    for (int side = limit; side > best; --side) { // @17
                        bool ok = west[i - side + 1][j] >= side && north[i][j - side + 1] >= side; // @18
                        if (ok) { // @19
                            best = side; // @20
                            break; // @21
                        }
                    }
                }
            }
        }
        return best * best; // @27
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,16);
in.range(int(a[0].size()),1,16);
for(const auto& row:a) for(int v:row) in.range(v,0,1);
return s.largest1BorderedSquare(a);
