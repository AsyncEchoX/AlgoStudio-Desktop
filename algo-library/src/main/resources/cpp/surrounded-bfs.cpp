class Solution {
public:
    vector<string> solve(vector<vector<char>>& board) { // @5
        vector<string> ans = vector<string>(); // @6
        if (int(board.size()) == 0) { // @7
            return ans; // @8
        }
        int m = int(board.size()); // @10
        int n = int(board[0].size()); // @11
        deque<int> queue = deque<int>(); // @12
        for (int i = 0; i < m; ++i) { // @13
            for (int j = 0; j < n; ++j) { // @14
                if ((i == 0 || j == 0 || i == m - 1 || j == n - 1) && board[i][j] == 'O') { // @15
                    board[i][j] = '#'; // @16
                    queue.push_back(i * n + j); // @17
                }
            }
        }
        vector<int> step = vector<int>{-1, 0, 1, 0, -1}; // @21
        while (int(queue.size()) > 0) { // @22
            int idValue = queue.front(); // @23
            queue.pop_front(); // @24
            for (int d = 0; d < 4; ++d) { // @25
                int r = idValue / n + step[d]; // @26
                int c = idValue % n + step[d + 1]; // @27
                if ((0 <= r && r < m) && (0 <= c && c < n) && board[r][c] == 'O') { // @28
                    board[r][c] = '#'; // @29
                    queue.push_back(r * n + c); // @30
                }
            }
        }
        for (int i = 0; i < m; ++i) { // @34
            for (int j = 0; j < n; ++j) { // @35
                board[i][j] = board[i][j] == '#' ? 'O' : 'X'; // @36
            }
            ans.push_back(string(board[i].begin(), board[i].end())); // @38
        }
        return ans; // @40
    }
};
%%
auto board = in.chars();
in.check(int(board.size()) <= 8, "棋盘最多 8 行。"s);
for (const auto& rowIn : board) {
    in.check(1 <= int(rowIn.size()) && int(rowIn.size()) <= 8, "棋盘最多 8 列。"s);
    for (char valueIn : rowIn) {
        in.check(valueIn == 'X' || valueIn == 'O', "只能用 X 和 O 表示棋盘。"s);
    }
}
return s.solve(board);
