class Solution {
public:
    bool isValidSudoku(vector<vector<char>>& board) { // @5
        for (int region = 0; region < 27; ++region) { // @6
            vector<bool> seen = vector<bool>(10); // @7
            for (int k = 0; k < 9; ++k) { // @8
                int r = region; // @9
                int c = k; // @10
                if (9 <= region && region < 18) { // @11
                    r = k; // @12
                    c = region - 9; // @13
                }
                if (region >= 18) { // @15
                    r = (region - 18) / 3 * 3 + k / 3; // @16
                    c = (region - 18) % 3 * 3 + k % 3; // @17
                }
                if (board[r][c] == '.') { // @19
                    continue; // @20
                }
                int value = (board[r][c] - '0'); // @22
                if (bool(seen[value])) { // @23
                    return false; // @24
                }
                seen[value] = true; // @26
            }
        }
        return true; // @29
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
