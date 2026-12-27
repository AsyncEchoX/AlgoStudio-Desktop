class Solution {
public:
    int orangesRotting(vector<vector<int>>& grid) { // @5
        int rows = int(grid.size()); // @6
        int cols = rows == 0 ? 0 : int(grid[0].size()); // @7
        int fresh = 0, minutes = 0; // @8
        queue<int> q; // @9 先进先出，保存已腐烂且待扩散的格编号
        for (int r = 0; r < rows; ++r) { // @10
            for (int c = 0; c < cols; ++c) { // @11
                if (grid[r][c] == 1) { // @12
                    ++fresh; // @13
                }
                if (grid[r][c] == 2) { // @15
                    q.push(r * cols + c); // @16
                }
            }
        }
        const array<int, 5> d = {-1, 0, 1, 0, -1}; // @20
        while (fresh > 0 && !q.empty()) { // @21
            int size = int(q.size()); // @22
            for (int i = 0; i < size; ++i) { // @23
                int p = q.front(); q.pop(); // @24 取出一个当前轮次的腐烂源
                int r = p / cols, c = p % cols; // @25
                for (int j = 0; j < 4; ++j) { // @26
                    int x = r + d[j], y = c + d[j + 1]; // @27
                    if (x < 0 || x >= rows || y < 0 || y >= cols || grid[x][y] != 1) continue; // @28
                    grid[x][y] = 2; // @29
                    --fresh; // @30
                    q.push(x * cols + y); // @31
                }
            }
            ++minutes; // @34
        }
        return fresh == 0 ? minutes : -1; // @36
    }
};
%%
auto g = in.grid();
in.check(g.size() <= 8 && (g.empty() || g[0].size() <= 8), "最多 8 × 8 格");
for (const auto& row : g) for (int x : row) in.range(x, 0, 2);
return s.orangesRotting(g);
