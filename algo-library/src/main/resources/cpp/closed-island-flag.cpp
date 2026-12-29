class Solution {
public:
    int closedIsland(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<int> dirs = vector<int>{1, 0, -1, 0, 1}; // @8
        int count = 0; // @9
        for (int r = 0; r < m; ++r) { // @10
            for (int c = 0; c < n; ++c) { // @11
                if (grid[r][c] != 0) { // @12
                    continue; // @13
                }
                bool closed = true; // @15
                deque<int> queue = deque<int>(); // @16
                queue.push_back(r * n + c); // @17
                grid[r][c] = 1; // @18
                while (int(queue.size()) > 0) { // @19
                    int pos = queue.front(); // @20
                    queue.pop_front(); // @21
                    int x = pos / n; // @22
                    int y = pos % n; // @23
                    if (x == 0 || y == 0 || x == m - 1 || y == n - 1) { // @24
                        closed = false; // @25
                    }
                    for (int d = 0; d < 4; ++d) { // @27
                        int nr = x + dirs[d]; // @28
                        int nc = y + dirs[d + 1]; // @29
                        if ((0 <= nr && nr < m) && (0 <= nc && nc < n) && grid[nr][nc] == 0) { // @30
                            grid[nr][nc] = 1; // @31
                            queue.push_back(nr * n + nc); // @32
                        }
                    }
                }
                if (closed) { // @36
                    count += 1; // @37
                }
            }
        }
        return count; // @41
    }
};
%%
auto grid = in.grid();
in.check(1 <= int(grid.size()) && int(grid.size()) <= 7, "矩阵行数超出范围。"s);
for (const auto& rowCheck : grid) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 7, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(0 <= cell && cell <= 1, "请检查矩阵中的值。"s);
    }
}
return s.closedIsland(grid);
