class Solution {
public:
    int longestLine(vector<vector<int>>& a) { // @5
        int m = int(a.size()); // @6
        int n = int(a[0].size()); // @7
        vector<int> dr = {0,1,1,1}; // @8
        vector<int> dc = {1,0,1,-1}; // @9
        int best = 0; // @10
        for (int d = 0; d < 4; ++d) { // @11
            for (int r = 0; r < m; ++r) { // @12
                for (int c = 0; c < n; ++c) { // @13
                    if (a[r][c] == 1) { // @14
                        int u = r - dr[d]; // @15
                        int v = c - dc[d]; // @16
                        if (u < 0 || u >= m || v < 0 || v >= n || a[u][v] == 0) { // @17
                            int x = r; // @18
                            int y = c; // @19
                            int length = 0; // @20
                            while (x >= 0 && x < m && y >= 0 && y < n && a[x][y] == 1) { // @21
                                length += 1; // @22
                                x += dr[d]; // @23
                                y += dc[d]; // @24
                            }
                            best = max(best, length); // @26
                        }
                    }
                }
            }
        }
        return best; // @32
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 8 && a[0].size() <= 8, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
return s.longestLine(a);
