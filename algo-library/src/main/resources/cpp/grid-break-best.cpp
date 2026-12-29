class Solution {
public:
    int shortestPath(vector<vector<int>>& grid, int k) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        if (k >= m + n - 3) { // @8
            return m + n - 2; // @9
        }
        vector<int> dirs = vector<int>{1, 0, -1, 0, 1}; // @11
        deque<vector<int>> queue = deque<vector<int>>(); // @12
        queue.push_back(vector<int>{0, 0, k}); // @13
        vector<vector<int>> best = vector<vector<int>>(m, vector<int>(n)); // @14
        for (int row = 0; row < m; ++row) { // @15
            fill(best[row].begin(), best[row].end(), -1); // @16
        }
        best[0][0] = k; // @18
        int moves = 0; // @19
        while (int(queue.size()) > 0) { // @20
            int size = int(queue.size()); // @21
            for (int step = 0; step < size; ++step) { // @22
                vector<int> state = queue.front(); // @23
                queue.pop_front(); // @24
                int x = state[0]; // @25
                int y = state[1]; // @26
                if (x == m - 1 && y == n - 1) { // @27
                    return moves; // @28
                }
                for (int d = 0; d < 4; ++d) { // @30
                    int r = x + dirs[d]; // @31
                    int c = y + dirs[d + 1]; // @32
                    bool outside = r < 0 || r >= m || c < 0 || c >= n; // @33
                    if (outside) { // @34
                        continue; // @35
                    }
                    int remain = state[2] - grid[r][c]; // @37
                    if (remain <= best[r][c]) { // @38
                        continue; // @39
                    }
                    best[r][c] = remain; // @41
                    queue.push_back(vector<int>{r, c, remain}); // @42
                }
            }
            moves += 1; // @45
        }
        return -1; // @47
    }
};
%%
auto grid = in.grid();
auto k = in.num();
in.check(1 <= int(grid.size()) && int(grid.size()) <= 6, "矩阵行数超出范围。"s);
for (const auto& rowCheck : grid) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 6, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(0 <= cell && cell <= 1, "请检查矩阵中的值。"s);
    }
}
in.check(0 <= k && k <= 36, "k 取值为 0 至 36。"s);
in.check(grid[0][0] == 0 && grid[int(grid.size()) - 1][int(grid[0].size()) - 1] == 0, "起点和终点都应是空地。"s);
return s.shortestPath(grid, k);
