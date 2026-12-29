class Solution {
public:
    int kthSmallest(vector<vector<int>>& grid, int k) { // @5
        priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>> heap = priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>>(); // @6
        for (int i = 0; i < int(grid.size()); ++i) { // @7
            heap.push(vector<int>{grid[i][0], i, 0}); // @8
        }
        for (int step = 0; step < k - 1; ++step) { // @10
            vector<int> top = heap.top(); // @11
            heap.pop(); // @12
            int i = top[1]; // @13
            int j = top[2] + 1; // @14
            if (j < int(grid.size())) { // @15
                heap.push(vector<int>{grid[i][j], i, j}); // @16
            }
        }
        vector<int> item = heap.top(); // @19
        return item[0]; // @20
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
