class Solution {
public:
    const array<int, 5> d = {-1, 0, 1, 0, -1}; // @5
    int numIslands(vector<vector<char>>& grid) { // @7 按引用修改已访问格子
        int count = 0; // @8
        for (int r = 0; r < int(grid.size()); ++r) { // @9
            for (int c = 0; c < int(grid[r].size()); ++c) { // @10
                if (grid[r][c] == '1') { // @11
                    ++count; // @12
                    fill(grid, r, c); // @13
                }
            }
        }
        return count; // @17
    }
private:
    void fill(vector<vector<char>>& a, int r, int c) { // @20
        a[r][c] = '2'; // @21
        for (int i = 0; i < 4; ++i) { // @22
            int x = r + d[i], y = c + d[i + 1]; // @23
            if (x < 0 || x >= int(a.size()) || y < 0 || y >= int(a[0].size())) continue; // @24
            if (a[x][y] == '1') fill(a, x, y); // @25
        }
        return; // @27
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
