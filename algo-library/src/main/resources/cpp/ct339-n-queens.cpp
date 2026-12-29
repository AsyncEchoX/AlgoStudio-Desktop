class Solution {
public:
    vector<vector<string>> solveNQueens(int n) { // @5
        vector<bool> cols = vector<bool>(n); // @6
        vector<bool> diag = vector<bool>(2 * n - 1); // @7
        vector<bool> anti = vector<bool>(2 * n - 1); // @8
        vector<string> path = vector<string>(); // @9
        vector<vector<string>> ans = vector<vector<string>>(); // @10
        place(n, cols, diag, anti, path, ans); // @11
        return ans; // @12
    }

    void place(int n, vector<bool>& cols, vector<bool>& diag, vector<bool>& anti, vector<string>& path, vector<vector<string>>& ans) { // @15
        int row = int(path.size()); // @16
        if (row == n) { // @17
            ans.push_back(path); // @18
            return; // @19
        }
        for (int col = 0; col < n; ++col) { // @21
            int down = row - col + n - 1; // @22
            int up = row + col; // @23
            bool attacked = bool(cols[col]) || bool(diag[down]) || bool(anti[up]); // @24
            if (attacked) { // @25
                continue; // @26
            }
            cols[col] = true; // @28
            diag[down] = true; // @29
            anti[up] = true; // @30
            string line = string(col, '.') + "Q"s + string(n - col - 1, '.'); // @31
            path.push_back(line); // @32
            place(n, cols, diag, anti, path, ans); // @33
            path.pop_back(); // @34
            cols[col] = false; // @35
            diag[down] = false; // @36
            anti[up] = false; // @37
        }
        return; // @39
    }
};
%%
auto n = in.num();
in.check(1 <= n && n <= 8, "n 取值为 1 至 8。"s);
return s.solveNQueens(n);
