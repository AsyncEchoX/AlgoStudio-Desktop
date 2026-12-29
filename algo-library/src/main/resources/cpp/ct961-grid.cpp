class Solution {
public:
    int findPaths(int m, int n, int maxMove, int startRow, int startColumn) { // @5
        int mod = 1000000007; // @6
        vector<vector<int>> prev(m, vector<int>(n)); // @7
        vector<int> dr = {-1, 1, 0, 0}; // @8
        vector<int> dc = {0, 0, -1, 1}; // @9
        for (int d = 1; d <= maxMove; ++d) { // @10
            vector<vector<int>> next(m, vector<int>(n)); // @11
            for (int i = 0; i < m; ++i) { // @12
                for (int j = 0; j < n; ++j) { // @13
                    int ways = 0; // @14
                    for (int dir = 0; dir < 4; ++dir) { // @15
                        int r = i + dr[dir]; // @16
                        int c = j + dc[dir]; // @17
                        if (r < 0 || r >= m || c < 0 || c >= n) { // @18
                            ways = (ways + 1) % mod; // @19
                        } else { // @20
                            ways = (ways + prev[r][c]) % mod; // @21
                        }
                    }
                    next[i][j] = ways; // @24
                }
            }
            prev = next; // @27
        }
        return prev[startRow][startColumn]; // @29
    }
};
%%
int a=in.range(in.num(),1,50);
int b=in.range(in.num(),1,50);
int c=in.range(in.num(),0,50);
int d=in.range(in.num(),0,49);
int e=in.range(in.num(),0,49);
in.range(d,0,a-1); in.range(e,0,b-1);
return s.findPaths(a, b, c, d, e);
