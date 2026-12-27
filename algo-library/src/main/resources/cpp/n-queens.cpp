class Solution {
public:
    vector<vector<string>> solveNQueens(int n) { // @5
        vector<string> board(n, string(n, '.')); // @6,7 每行初始化为 n 个空格标记
        vector<vector<string>> ans; // @8
        vector<char> col(n), sum(2*n-1), diff(2*n-1); // 分别标记列和两个对角线方向，初始均未占用
        dfs(0, board, col, sum, diff, ans); // @9
        return ans; // @10
    }
private:
    void dfs(int r, vector<string>& board, vector<char>& col, vector<char>& sum, vector<char>& diff, vector<vector<string>>& ans) { // @13,14 r 是待放皇后的行
        int n = int(board.size()); // @15
        if (r == n) { // @16
            vector<string> copy; // @17 独立保存一个完整棋盘
            for (const string& row : board) copy.push_back(row); // @18 按行复制
            ans.push_back(move(copy)); // @19 转移副本的所有权，后续修改不会影响答案
            return; // @20
        }
        for (int c = 0; c < n; ++c) { // @22
            int u = r + c, v = r - c + n - 1; // @23
            if (col[c] || sum[u] || diff[v]) continue; // @24
            col[c] = sum[u] = diff[v] = true; // @25
            board[r][c] = 'Q'; // @26
            dfs(r + 1, board, col, sum, diff, ans); // @27
            board[r][c] = '.'; // @28
            col[c] = sum[u] = diff[v] = false; // @29
        }
        return; // @31
    }
};
%%
return s.solveNQueens(in.range(in.num(), 1, 6));
