class Solution {
public:
    int numDistinctIslands(vector<vector<int>>& grid) { // @5
        unordered_set<string> shapes = unordered_set<string>(); // @6
        vector<int> dirs = vector<int>{1, 0, -1, 0, 1}; // @7
        int m = int(grid.size()); // @8
        int n = int(grid[0].size()); // @9
        for (int r = 0; r < m; ++r) { // @10
            for (int c = 0; c < n; ++c) { // @11
                if (grid[r][c] == 0) { // @12
                    continue; // @13
                }
                deque<int> queue = deque<int>(); // @15
                queue.push_back(r * n + c); // @16
                grid[r][c] = 0; // @17
                string code = string(); // @18
                while (int(queue.size()) > 0) { // @19
                    int pos = queue.front(); // @20
                    queue.pop_front(); // @21
                    int x = pos / n; // @22
                    int y = pos % n; // @23
                    code.append(to_string(x - r) + ","s + to_string(y - c) + ";"s); // @24
                    for (int d = 0; d < 4; ++d) { // @25
                        int nr = x + dirs[d]; // @26
                        int nc = y + dirs[d + 1]; // @27
                        if ((0 <= nr && nr < m) && (0 <= nc && nc < n) && grid[nr][nc] == 1) { // @28
                            grid[nr][nc] = 0; // @29
                            queue.push_back(nr * n + nc); // @30
                        }
                    }
                }
                shapes.insert(code); // @34
            }
        }
        return int(shapes.size()); // @37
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
return s.numDistinctIslands(grid);
