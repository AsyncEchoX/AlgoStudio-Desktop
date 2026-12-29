class Solution {
public:
    int trapRainWater(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<vector<bool>> seen = vector<vector<bool>>(m, vector<bool>(n)); // @8
        priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>> heap = priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>>(); // @9
        for (int i = 0; i < m; ++i) { // @10
            for (int j = 0; j < n; ++j) { // @11
                if (i == 0 || j == 0 || i == m - 1 || j == n - 1) { // @12
                    heap.push(vector<int>{grid[i][j], i, j}); // @13
                    seen[i][j] = true; // @14
                }
            }
        }
        vector<int> dirs = vector<int>{-1, 0, 1, 0, -1}; // @18
        int answer = 0; // @19
        while (int(heap.size()) > 0) { // @20
            vector<int> edge = heap.top(); // @21
            heap.pop(); // @22
            int height = edge[0]; // @23
            for (int d = 0; d < 4; ++d) { // @24
                int r = edge[1] + dirs[d]; // @25
                int c = edge[2] + dirs[d + 1]; // @26
                bool invalid = r < 0 || r >= m || c < 0 || c >= n || bool(seen[r][c]); // @27
                if (invalid) { // @28
                    continue; // @29
                }
                seen[r][c] = true; // @31
                answer += std::max(0, height - grid[r][c]); // @32
                int level = std::max(height, grid[r][c]); // @33
                heap.push(vector<int>{level, r, c}); // @34
            }
        }
        return answer; // @37
    }
};
%%
auto grid = in.grid();
in.check(1 <= int(grid.size()) && int(grid.size()) <= 7, "矩阵行数超出范围。"s);
for (const auto& rowCheck : grid) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 7, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(0 <= cell && cell <= 20000, "请检查矩阵中的值。"s);
    }
}
return s.trapRainWater(grid);
