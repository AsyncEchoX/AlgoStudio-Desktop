class Solution {
public:
    int maximalRectangle(vector<vector<char>>& grid) { // @5
        if (int(grid.size()) == 0) { // @6
            return 0; // @7
        }
        int n = int(grid[0].size()); // @9
        vector<int> height = vector<int>(n); // @10
        vector<int> left = vector<int>(n); // @11
        vector<int> right = vector<int>(n); // @12
        fill(right.begin(), right.end(), n); // @13
        int best = 0; // @14
        for (int i = 0; i < int(grid.size()); ++i) { // @15
            int low = 0; // @16
            for (int j = 0; j < n; ++j) { // @17
                if (grid[i][j] == '1') { // @18
                    height[j] += 1; // @19
                    left[j] = std::max(left[j], low); // @20
                } else { // @21
                    height[j] = 0; // @22
                    left[j] = 0; // @23
                    low = j + 1; // @24
                }
            }
            int high = n; // @27
            for (int j = n - 1; j > -1; --j) { // @28
                if (grid[i][j] == '1') { // @29
                    right[j] = std::min(right[j], high); // @30
                    best = std::max(best, (right[j] - left[j]) * height[j]); // @31
                } else { // @32
                    high = j; // @33
                    right[j] = n; // @34
                }
            }
        }
        return best; // @38
    }
};
%%
auto grid = in.chars();
in.check(int(grid.size()) <= 10, "最多 10 行。"s);
for (const auto& rowCheck : grid) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 12, "每行 1 至 12 列。"s);
    for (char chIn : rowCheck) {
        in.check(chIn == '0' || chIn == '1', "矩阵内只能使用 0 或 1。"s);
    }
}
return s.maximalRectangle(grid);
