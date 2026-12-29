class Solution {
public:
    int kthSmallest(vector<vector<int>>& grid, int k) { // @5
        int n = int(grid.size()); // @6
        int low = grid[0][0]; // @7
        int high = grid[n - 1][n - 1]; // @8
        while (low < high) { // @9
            int mid = low + (high - low) / 2; // @10
            int i = n - 1; // @11
            int j = 0; // @12
            int count = 0; // @13
            while (i >= 0 && j < n) { // @14
                if (grid[i][j] <= mid) { // @15
                    count += i + 1; // @16
                    j += 1; // @17
                } else { // @18
                    i -= 1; // @19
                }
            }
            if (count < k) { // @22
                low = mid + 1; // @23
            } else { // @24
                high = mid; // @25
            }
        }
        return low; // @28
    }
};
%%
auto grid = in.grid();
auto k = in.num();
in.check(1 <= int(grid.size()) && int(grid.size()) <= 9, "矩阵行数超出范围。"s);
for (const auto& rowCheck : grid) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 9, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(-1000000000 <= cell && cell <= 1000000000, "请检查矩阵中的值。"s);
    }
}
int sizeIn = int(grid.size());
in.check(1 <= k && k <= sizeIn * sizeIn, "排名超出了格子总数。"s);
for (int r = 0; r < sizeIn; ++r) {
    in.check(int(grid[r].size()) == sizeIn, "矩阵必须为方阵。"s);
    for (int c = 0; c < sizeIn; ++c) {
        in.check((r == 0 || grid[r - 1][c] <= grid[r][c]) && (c == 0 || grid[r][c - 1] <= grid[r][c]), "矩阵各行各列需非递减。"s);
    }
}
return s.kthSmallest(grid, k);
