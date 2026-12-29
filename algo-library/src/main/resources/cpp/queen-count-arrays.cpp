class Solution {
public:
    int totalNQueens(int n) { // @5
        vector<bool> cols = vector<bool>(n); // @6
        vector<bool> diag = vector<bool>(2 * n - 1); // @7
        vector<bool> anti = vector<bool>(2 * n - 1); // @8
        vector<int> path = vector<int>(); // @9
        int answer = place(n, cols, diag, anti, path); // @10
        return answer; // @11
    }

    int place(int n, vector<bool>& cols, vector<bool>& diag, vector<bool>& anti, vector<int>& path) { // @14
        int row = int(path.size()); // @15
        if (row == n) { // @16
            return 1; // @17
        }
        int total = 0; // @19
        for (int col = 0; col < n; ++col) { // @20
            int a = row - col + n - 1; // @21
            int b = row + col; // @22
            bool attacked = bool(cols[col]) || bool(diag[a]) || bool(anti[b]); // @23
            if (attacked) { // @24
                continue; // @25
            }
            cols[col] = true; // @27
            diag[a] = true; // @28
            anti[b] = true; // @29
            path.push_back(col); // @30
            int count = place(n, cols, diag, anti, path); // @31
            total += count; // @32
            path.pop_back(); // @33
            cols[col] = false; // @34
            diag[a] = false; // @35
            anti[b] = false; // @36
        }
        return total; // @38
    }
};
%%
auto n = in.num();
in.check(1 <= n && n <= 9, "n 取值为 1 至 9。"s);
return s.totalNQueens(n);
