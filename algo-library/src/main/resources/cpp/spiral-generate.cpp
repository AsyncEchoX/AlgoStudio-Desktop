class Solution {
public:
    vector<vector<int>> generateMatrix(int n) { // @5
        vector<vector<int>> grid = vector<vector<int>>(n, vector<int>(n)); // @6
        int low = 0; // @7
        int high = n - 1; // @8
        int value = 1; // @9
        while (low < high) { // @10
            for (int j = low; j < high; ++j) { // @11
                grid[low][j] = value; // @12
                value += 1; // @13
            }
            for (int i = low; i < high; ++i) { // @15
                grid[i][high] = value; // @16
                value += 1; // @17
            }
            for (int j = high; j > low; --j) { // @19
                grid[high][j] = value; // @20
                value += 1; // @21
            }
            for (int i = high; i > low; --i) { // @23
                grid[i][low] = value; // @24
                value += 1; // @25
            }
            low += 1; // @27
            high -= 1; // @28
        }
        if (low == high) { // @30
            grid[low][low] = value; // @31
        }
        return grid; // @33
    }
};
%%
auto n = in.num();
in.check(1 <= n && n <= 10, "n 取值为 1 至 10。"s);
return s.generateMatrix(n);
