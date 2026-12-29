class Solution {
public:
    int maximalRectangle(vector<vector<char>>& grid) { // @5
        if (int(grid.size()) == 0) { // @6
            return 0; // @7
        }
        int n = int(grid[0].size()); // @9
        vector<int> height = vector<int>(n + 1); // @10
        int best = 0; // @11
        for (int i = 0; i < int(grid.size()); ++i) { // @12
            vector<int> stack = vector<int>(); // @13
            for (int j = 0; j < n; ++j) { // @14
                height[j] = grid[i][j] == '1' ? height[j] + 1 : 0; // @15
            }
            for (int j = 0; j < n + 1; ++j) { // @17
                while (int(stack.size()) > 0 && height[stack.back()] > height[j]) { // @18
                    int top = stack.back(); // @19
                    stack.pop_back(); // @20
                    int left = int(stack.size()) == 0 ? 0 : stack.back() + 1; // @21
                    int area = height[top] * (j - left); // @22
                    best = std::max(best, area); // @23
                }
                stack.push_back(j); // @25
            }
        }
        return best; // @28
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
