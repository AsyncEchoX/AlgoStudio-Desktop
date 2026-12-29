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
        vector<vector<int>> seen = vector<vector<int>>(m * n, vector<int>(k + 1)); // @14
        seen[0][k] = 1; // @15
        int moves = 0; // @16
        while (int(queue.size()) > 0) { // @17
            int size = int(queue.size()); // @18
            for (int step = 0; step < size; ++step) { // @19
                vector<int> state = queue.front(); // @20
                queue.pop_front(); // @21
                int x = state[0]; // @22
                int y = state[1]; // @23
                if (x == m - 1 && y == n - 1) { // @24
                    return moves; // @25
                }
                for (int d = 0; d < 4; ++d) { // @27
                    int r = x + dirs[d]; // @28
                    int c = y + dirs[d + 1]; // @29
                    bool outside = r < 0 || r >= m || c < 0 || c >= n; // @30
                    if (outside) { // @31
                        continue; // @32
                    }
                    int remain = state[2] - grid[r][c]; // @34
                    int code = r * n + c; // @35
                    bool rejected = remain < 0 || seen[code][remain] != 0; // @36
                    if (rejected) { // @37
                        continue; // @38
                    }
                    seen[code][remain] = 1; // @40
                    queue.push_back(vector<int>{r, c, remain}); // @41
                }
            }
            moves += 1; // @44
        }
        return -1; // @46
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
