class Solution {
public:
    bool isValidSudoku(vector<vector<char>>& board) { // @5
        vector<int> rows = vector<int>(9); // @6
        vector<int> cols = vector<int>(9); // @7
        vector<int> boxes = vector<int>(9); // @8
        for (int i = 0; i < 9; ++i) { // @9
            for (int j = 0; j < 9; ++j) { // @10
                if (board[i][j] == '.') { // @11
                    continue; // @12
                }
                int bit = 1 << (board[i][j] - '0') - 1; // @14
                int box = i / 3 * 3 + j / 3; // @15
                int used = (rows[i] | cols[j]) | boxes[box]; // @16
                if ((used & bit) != 0) { // @17
                    return false; // @18
                }
                rows[i] |= bit; // @20
                cols[j] |= bit; // @21
                boxes[box] |= bit; // @22
            }
        }
        return true; // @25
    }
};
%%
auto board = in.chars();
in.check(int(board.size()) == 9, "必须输入九行。"s);
for (const auto& row : board) {
    in.check(int(row.size()) == 9, "每行必须包含九个位置。"s);
    for (char ch : row) {
        in.check("123456789."s.find(ch) != string::npos, "输入只能包含数字一到九和点号。"s);
    }
}
return s.isValidSudoku(board);
