class Solution {
public:
    int islandPerimeter(vector<vector<int>>& grid) { // @5
        int answer = 0; // @6
        for (int r = 0; r < int(grid.size()); ++r) { // @7
            for (int c = 0; c < int(grid[0].size()); ++c) { // @8
                if (grid[r][c] == 0) { // @9
                    continue; // @10
                }
                answer += 4; // @12
                if (r > 0 && grid[r - 1][c] == 1) { // @13
                    answer -= 2; // @14
                }
                if (c > 0 && grid[r][c - 1] == 1) { // @16
                    answer -= 2; // @17
                }
            }
        }
        return answer; // @21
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
return s.islandPerimeter(grid);
