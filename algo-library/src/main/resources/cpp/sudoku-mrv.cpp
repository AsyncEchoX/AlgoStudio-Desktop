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
        bool solved = fillCells(board, cells, 0, rows, cols, boxes); // @23
        vector<string> ans = vector<string>(); // @24
        if (solved) { // @25
            for (const auto& row : board) { // @26
                ans.push_back(string(row.begin(), row.end())); // @27
            }
        }
        return ans; // @30
    }

    bool fillCells(vector<vector<char>>& board, vector<int>& cells, int pos, vector<int>& rows, vector<int>& cols, vector<int>& boxes) { // @33
        if (pos == int(cells.size())) { // @34
            return true; // @35
        }
        int best = pos; // @37
        int count = 10; // @38
        int mask = 0; // @39
        for (int i = pos; i < int(cells.size()); ++i) { // @40
            int r = cells[i] / 9; // @41
            int c = cells[i] % 9; // @42
            int available = 511 & ~((rows[r] | cols[c]) | boxes[r / 3 * 3 + c / 3]); // @43
            int size = __builtin_popcount((unsigned) available); // @44
            if (size < count) { // @45
                count = size; // @46
                best = i; // @47
                mask = available; // @48
                if (size <= 1) { // @49
                    break; // @50
                }
            }
        }
        int cell = cells[best]; // @54
        cells[best] = cells[pos]; // @55
        cells[pos] = cell; // @56
        int r = cell / 9; // @57
        int c = cell % 9; // @58
        int group = r / 3 * 3 + c / 3; // @59
        while (mask != 0) { // @60
            int bit = mask & -mask; // @61
            mask -= bit; // @62
            board[r][c] = char(49 + __builtin_popcount((unsigned) (bit - 1))); // @63
            rows[r] |= bit; // @64
            cols[c] |= bit; // @65
            boxes[group] |= bit; // @66
            bool ok = fillCells(board, cells, pos + 1, rows, cols, boxes); // @67
            if (ok) { // @68
                return true; // @69
            }
            rows[r] ^= bit; // @71
            cols[c] ^= bit; // @72
            boxes[group] ^= bit; // @73
            board[r][c] = '.'; // @74
        }
        cells[pos] = cells[best]; // @76
        cells[best] = cell; // @77
        return false; // @78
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
