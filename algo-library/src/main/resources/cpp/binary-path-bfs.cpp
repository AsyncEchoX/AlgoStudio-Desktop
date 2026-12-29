class Solution {
public:
    int shortestPathBinaryMatrix(vector<vector<int>>& grid) { // @5
        int n = int(grid.size()); // @6
        if (grid[0][0] == 1 || grid[n - 1][n - 1] == 1) { // @7
            return -1; // @8
        }
        vector<int> dr = vector<int>{-1, -1, -1, 0, 0, 1, 1, 1}; // @10
        vector<int> dc = vector<int>{-1, 0, 1, -1, 1, -1, 0, 1}; // @11
        vector<vector<int>> dist = vector<vector<int>>(n, vector<int>(n)); // @12
        dist[0][0] = 1; // @13
        deque<int> queue = deque<int>(); // @14
        queue.push_back(0); // @15
        while (int(queue.size()) > 0) { // @16
            int pos = queue.front(); // @17
            queue.pop_front(); // @18
            int r = pos / n; // @19
            int c = pos % n; // @20
            if (r == n - 1 && c == n - 1) { // @21
                return dist[r][c]; // @22
            }
            for (int d = 0; d < 8; ++d) { // @24
                int x = r + dr[d]; // @25
                int y = c + dc[d]; // @26
                if ((0 <= x && x < n) && (0 <= y && y < n) && grid[x][y] == 0 && dist[x][y] == 0) { // @27
                    dist[x][y] = dist[r][c] + 1; // @28
                    queue.push_back(x * n + y); // @29
                }
            }
        }
        return -1; // @33
    }
};
%%
auto grid = in.grid();
in.check(1 <= int(grid.size()) && int(grid.size()) <= 8, "矩阵行数超出范围。"s);
for (const auto& rowCheck : grid) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 8, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(0 <= cell && cell <= 1, "请检查矩阵中的值。"s);
    }
}
in.check(int(grid.size()) == int(grid[0].size()), "请输入行列数相等的网格。"s);
return s.shortestPathBinaryMatrix(grid);
