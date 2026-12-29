class Solution {
public:
    vector<vector<int>> generateMatrix(int n) { // @5
        vector<vector<int>> grid = vector<vector<int>>(n, vector<int>(n)); // @6
        vector<int> steps = vector<int>{0, 1, 0, -1, 0}; // @7
        int direction = 0; // @8
        int i = 0; // @9
        int j = 0; // @10
        for (int value = 1; value < n * n + 1; ++value) { // @11
            grid[i][j] = value; // @12
            if (value == n * n) { // @13
                break; // @14
            }
            int r = i + steps[direction]; // @16
            int c = j + steps[direction + 1]; // @17
            if (r < 0 || r >= n || c < 0 || c >= n || grid[r][c] != 0) { // @18
                direction = (direction + 1) % 4; // @19
            }
            i += steps[direction]; // @21
            j += steps[direction + 1]; // @22
        }
        return grid; // @24
    }
};
%%
auto n = in.num();
in.check(1 <= n && n <= 10, "n 取值为 1 至 10。"s);
return s.generateMatrix(n);
