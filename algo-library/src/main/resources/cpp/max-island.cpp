class Solution {
public:
    int maxAreaOfIsland(vector<vector<int>>& a) { // @5
        int m = a.size(), n = m == 0 ? 0 : a[0].size(); // @6
        int dr[] = {-1, 0, 1, 0}; // @7
        int dc[] = {0, 1, 0, -1}; // @8
        int best = 0; // @9
        for (int i = 0; i < m; i++) { // @10
            for (int j = 0; j < n; j++) { // @11
                if (a[i][j] == 1) { // @12
                    int r = i, c = j, area = 1; // @13
                    a[r][c] = -1; // @14
                    while (true) { // @15
                        int d = 0; // @16
                        while (d < 4) { // @17
                            int x = r + dr[d], y = c + dc[d]; // @18
                            if (x >= 0 && x < m && y >= 0 && y < n && a[x][y] == 1) break; // @19
                            d++; // @20
                        }
                        if (d < 4) { // @22
                            r += dr[d]; // @23
                            c += dc[d]; // @24
                            a[r][c] = -2 - d; // @25
                            area++; // @26
                        } else { // @27
                            int mark = a[r][c]; // @28
                            a[r][c] = 0; // @29
                            if (mark == -1) break; // @30
                            int from = -2 - mark; // @31
                            r -= dr[from]; // @32
                            c -= dc[from]; // @33
                        }
                    }
                    best = max(best, area); // @36
                }
            }
        }
        return best; // @40
    }
};
%%
auto a=in.grid();
in.check(a.size()<=16,"最多 16 行");
for(auto& row:a){in.check(row.size()<=16,"最多 16 列"); for(int x:row)in.check(x==0||x==1,"地图只允许填写 0 或 1");}
return s.maxAreaOfIsland(a);
