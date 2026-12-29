class Solution {
public:
    vector<vector<string>> solveNQueens(int n) { // @5
        vector<vector<string>> ans = vector<vector<string>>(); // @6
        vector<string> path = vector<string>(); // @7
        place(n, 0, 0, 0, path, ans); // @8
        return ans; // @9
    }

    void place(int n, int cols, int rising, int falling, vector<string>& path, vector<vector<string>>& ans) { // @12
        if (int(path.size()) == n) { // @13
            ans.push_back(path); // @14
            return; // @15
        }
        int full = (1 << n) - 1; // @17
        int free = full & ~((cols | rising) | falling); // @18
        while (free != 0) { // @19
            int bit = free & -free; // @20
            free -= bit; // @21
            int col = 0; // @22
            while (1 << col != bit) { // @23
                col += 1; // @24
            }
            string row = string(col, '.') + "Q"s + string(n - col - 1, '.'); // @26
            path.push_back(row); // @27
            place(n, cols | bit, (rising | bit) << 1, (falling | bit) >> 1, path, ans); // @28
            path.pop_back(); // @29
        }
        return; // @31
    }
};
%%
auto n = in.num();
in.check(1 <= n && n <= 6, "n 取值为 1 至 6。"s);
return s.solveNQueens(n);
