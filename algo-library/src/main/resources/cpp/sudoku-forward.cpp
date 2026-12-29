class Solution {
public:
    vector<string> solveSudoku(vector<vector<char>>& board) { // @5
        vector<int> rows = vector<int>(9); // @6
        vector<int> cols = vector<int>(9); // @7
        vector<int> boxes = vector<int>(9); // @8
        vector<int> cells = vector<int>(); // @9
        for (int r = 0; r < 9; ++r) { // @10
            for (int c = 0; c < 9; ++c) { // @11
                if (board[r][c] == '.') { // @12
                    cells.push_back(9 * r + c); // @13
                    continue; // @14
                }
                int group = r / 3 * 3 + c / 3; // @16
                int bit = 1 << (board[r][c] - '0') - 1; // @17
                rows[r] |= bit; // @18
                cols[c] |= bit; // @19
                boxes[group] |= bit; // @20
            }
        }
        vector<int> options = vector<int>(81); // @23
        for (int cell : cells) { // @24
            int r = cell / 9; // @25
            int c = cell % 9; // @26
            options[cell] = 511 & ~((rows[r] | cols[c]) | boxes[r / 3 * 3 + c / 3]); // @27
        }
        bool solved = propagate(board, cells, options); // @29
        vector<string> ans = vector<string>(); // @30
        if (solved) { // @31
            for (const auto& row : board) { // @32
                ans.push_back(string(row.begin(), row.end())); // @33
            }
        }
        return ans; // @36
    }

    bool propagate(vector<vector<char>>& board, vector<int>& cells, vector<int>& options) { // @39
        int chosen = -1; // @40
        for (int cell : cells) { // @41
            if (board[cell / 9][cell % 9] != '.') { // @42
                continue; // @43
            }
            if (options[cell] == 0) { // @45
                return false; // @46
            }
            chosen = cell; // @48
            if ((options[cell] & options[cell] - 1) == 0) { // @49
                break; // @50
            }
        }
        if (chosen < 0) { // @53
            return true; // @54
        }
        int r = chosen / 9; // @56
        int c = chosen % 9; // @57
        int boxStart = r / 3 * 27 + c / 3 * 3; // @58
        int choices = options[chosen]; // @59
        while (choices > 0) { // @60
            int bit = choices & -choices; // @61
            choices -= bit; // @62
            board[r][c] = char(49 + __builtin_popcount((unsigned) (bit - 1))); // @63
            vector<int> following = options; // @64
            for (int i = 0; i < 9; ++i) { // @65
                following[r * 9 + i] &= ~bit; // @66
                following[i * 9 + c] &= ~bit; // @67
                following[boxStart + i / 3 * 9 + i % 3] &= ~bit; // @68
            }
            bool solved = propagate(board, cells, following); // @70
            if (solved) { // @71
                return true; // @72
            }
            board[r][c] = '.'; // @74
        }
        return false; // @76
    }
};
%%
auto board = in.chars();
in.check(int(board.size()) == 9 && int(board[0].size()) == 9, "需要九个长度为 9 的字符串。"s);
vector<int> rowsIn = vector<int>(9);
vector<int> colsIn = vector<int>(9);
vector<int> boxesIn = vector<int>(9);
for (int r = 0; r < 9; ++r) {
    for (int c = 0; c < 9; ++c) {
        char ch = board[r][c];
        if (ch == '.') {
            continue;
        }
        in.check('1' <= ch && ch <= '9', "盘面只允许 1 至 9 和点号。"s);
        int groupIn = r / 3 * 3 + c / 3;
        int mark = 1 << (ch - '0');
        in.check((((rowsIn[r] | colsIn[c]) | boxesIn[groupIn]) & mark) == 0, "初始行、列或宫内已有重复数字。"s);
        rowsIn[r] |= mark;
        colsIn[c] |= mark;
        boxesIn[groupIn] |= mark;
    }
}
return s.solveSudoku(board);
