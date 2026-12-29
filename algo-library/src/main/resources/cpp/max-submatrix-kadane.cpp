class Solution {
public:
    vector<int> getMaxMatrix(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        bool rows = m <= n; // @8
        int shortSide = std::min(m, n); // @9
        int longSide = std::max(m, n); // @10
        int best = grid[0][0]; // @11
        vector<int> ans = vector<int>{0, 0, 0, 0}; // @12
        int bestKey = 0; // @13
        for (int low = 0; low < shortSide; ++low) { // @14
            vector<int> sums = vector<int>(longSide); // @15
            for (int high = low; high < shortSide; ++high) { // @16
                int total = 0; // @17
                int start = 0; // @18
                for (int end = 0; end < longSide; ++end) { // @19
                    sums[end] += rows ? grid[high][end] : grid[end][high]; // @20
                    if (total < 0) { // @21
                        start = end; // @22
                        total = 0; // @23
                    }
                    total += sums[end]; // @25
                    int top = rows ? low : start; // @26
                    int left = rows ? start : low; // @27
                    int bottom = rows ? high : end; // @28
                    int right = rows ? end : high; // @29
                    int key = ((top * n + left) * m + bottom) * n + right; // @30
                    if (total > best || total == best && key < bestKey) { // @31
                        best = total; // @32
                        bestKey = key; // @33
                        ans = vector<int>{top, left, bottom, right}; // @34
                    }
                }
            }
        }
        return ans; // @39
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
return s.getMaxMatrix(grid);
