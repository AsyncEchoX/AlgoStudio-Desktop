class Solution {
public:
    int longestIncreasingPath(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<vector<int>> degree = vector<vector<int>>(m, vector<int>(n)); // @8
        deque<int> queue = deque<int>(); // @9
        vector<int> step = vector<int>{-1, 0, 1, 0, -1}; // @10
        for (int i = 0; i < m; ++i) { // @11
            for (int j = 0; j < n; ++j) { // @12
                for (int k = 0; k < 4; ++k) { // @13
                    int r = i + step[k]; // @14
                    int c = j + step[k + 1]; // @15
                    if ((0 <= r && r < m) && (0 <= c && c < n) && grid[r][c] > grid[i][j]) { // @16
                        degree[i][j] += 1; // @17
                    }
                }
                if (degree[i][j] == 0) { // @20
                    queue.push_back(i * n + j); // @21
                }
            }
        }
        int levels = 0; // @25
        while (int(queue.size()) > 0) { // @26
            int size = int(queue.size()); // @27
            levels += 1; // @28
            for (int p = 0; p < size; ++p) { // @29
                int i = queue.front() / n; // @30
                int j = queue.front() % n; // @31
                queue.pop_front(); // @32
                for (int k = 0; k < 4; ++k) { // @33
                    int r = i + step[k]; // @34
                    int c = j + step[k + 1]; // @35
                    if ((0 <= r && r < m) && (0 <= c && c < n) && grid[r][c] < grid[i][j]) { // @36
                        degree[r][c] -= 1; // @37
                        if (degree[r][c] == 0) { // @38
                            queue.push_back(r * n + c); // @39
                        }
                    }
                }
            }
        }
        return levels; // @45
    }
};
%%
auto grid = in.grid();
in.check(1 <= int(grid.size()) && int(grid.size()) <= 7, "矩阵行数超出范围。"s);
for (const auto& rowCheck : grid) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 7, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(-1000 <= cell && cell <= 1000, "请检查矩阵中的值。"s);
    }
}
return s.longestIncreasingPath(grid);
