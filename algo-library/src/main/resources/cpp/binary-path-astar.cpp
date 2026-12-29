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
        priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>> heap = priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>>(); // @14
        heap.push(vector<int>{n, 1, 0, 0}); // @15
        while (int(heap.size()) > 0) { // @16
            vector<int> state = heap.top(); // @17
            heap.pop(); // @18
            int length = state[1]; // @19
            int r = state[2]; // @20
            int c = state[3]; // @21
            if (length != dist[r][c]) { // @22
                continue; // @23
            }
            if (r == n - 1 && c == n - 1) { // @25
                return length; // @26
            }
            for (int d = 0; d < 8; ++d) { // @28
                int x = r + dr[d]; // @29
                int y = c + dc[d]; // @30
                bool blocked = x < 0 || y < 0 || x >= n || y >= n || grid[x][y] != 0; // @31
                if (blocked) { // @32
                    continue; // @33
                }
                int nextLength = length + 1; // @35
                if (dist[x][y] == 0 || nextLength < dist[x][y]) { // @36
                    dist[x][y] = nextLength; // @37
                    int estimate = nextLength + std::max(n - 1 - x, n - 1 - y); // @38
                    heap.push(vector<int>{estimate, nextLength, x, y}); // @39
                }
            }
        }
        return -1; // @43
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
