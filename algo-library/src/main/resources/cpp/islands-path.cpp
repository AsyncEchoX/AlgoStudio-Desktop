class Solution {
public:
    int numIslands(vector<vector<char>>& a) { // @5
        int m = a.size(), n = m ? a[0].size() : 0; // @6
        int delta[] = {-1, 0, 1, 0, -1}; // @7
        int count = 0; // @8
        for (int i = 0; i < m; i++) { // @9
            for (int j = 0; j < n; j++) { // @10
                if (a[i][j] != '1') continue; // @11
                count++; // @12
                int r = i, c = j; // @13
                a[r][c] = 'S'; // @14
                while (true) { // @15
                    int d = 0; // @16
                    while (d < 4) { // @17
                        int x = r + delta[d], y = c + delta[d+1]; // @18
                        if (x >= 0 && x < m && y >= 0 && y < n && a[x][y] == '1') break; // @19
                        d++; // @20
                    }
                    if (d < 4) { // @22
                        r += delta[d]; // @23
                        c += delta[d+1]; // @24
                        a[r][c] = (char)('a' + d); // @25
                    } else { // @26
                        char from = a[r][c]; // @27
                        a[r][c] = '0'; // @28
                        if (from == 'S') break; // @29
                        r -= delta[from - 'a']; // @30
                        c -= delta[from - 'a' + 1]; // @31
                    }
                }
            }
        }
        return count; // @36
    }
};
%%
auto g = in.chars();
in.check(g.size() <= 8 && (g.empty() || g[0].size() <= 8), "最多 8 × 8 格");
for (const auto& row : g) {
    in.check(!row.empty() && row.size() == g[0].size(), "网格各行必须等长");
    for (char x : row) in.check(x == '0' || x == '1', "每行只含 0、1，行间用空格分隔");
}
return s.numIslands(g);
