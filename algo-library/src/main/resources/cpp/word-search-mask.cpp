class Solution {
public:
    bool exist(vector<vector<char>>& board, const string& word) { // @5
        if (int(word.size()) == 0) { // @6
            return true; // @7
        }
        unordered_map<char, int> freq = unordered_map<char, int>(); // @9
        for (const auto& cells : board) { // @10
            for (char symbol : cells) { // @11
                freq[symbol] = (freq.contains(symbol) ? freq.at(symbol) : 0) + 1; // @12
            }
        }
        for (char need : word) { // @15
            if ((freq.contains(need) ? freq.at(need) : 0) == 0) { // @16
                return false; // @17
            }
            freq[need] -= 1; // @19
        }
        for (int row = 0; row < int(board.size()); ++row) { // @21
            for (int col = 0; col < int(board[row].size()); ++col) { // @22
                bool found = visit(board, word, row, col, 0, 0); // @23
                if (found) { // @24
                    return true; // @25
                }
            }
        }
        return false; // @29
    }

    bool visit(vector<vector<char>>& board, const string& word, int r, int c, int pos, int mask) { // @32
        if (r < 0 || r >= int(board.size()) || c < 0 || c >= int(board[0].size())) { // @33
            return false; // @34
        }
        int bit = 1 << r * int(board[0].size()) + c; // @36
        if ((mask & bit) != 0 || board[r][c] != word[pos]) { // @37
            return false; // @38
        }
        if (pos + 1 == int(word.size())) { // @40
            return true; // @41
        }
        mask |= bit; // @43
        vector<int> dr = vector<int>{1, -1, 0, 0}; // @44
        vector<int> dc = vector<int>{0, 0, 1, -1}; // @45
        for (int k = 0; k < 4; ++k) { // @46
            bool found = visit(board, word, r + dr[k], c + dc[k], pos + 1, mask); // @47
            if (found) { // @48
                return true; // @49
            }
        }
        return false; // @52
    }
};
%%
auto board = in.chars();
auto word = in.line();
for (const auto& line : board) {
    for (char letter : line) {
        in.check(65 <= static_cast<int>(letter) && static_cast<int>(letter) <= 90 || 97 <= static_cast<int>(letter) && static_cast<int>(letter) <= 122, "格子中应为英文字母。"s);
    }
}
in.check(int(board.size()) <= 5 && (int(board.size()) == 0 || int(board[0].size()) <= 5), "网格最多 5 行 5 列。"s);
in.check(0 <= int(word.size()) && int(word.size()) <= 7, "word 长度应在 0 到 7 之间。"s);
for (char symbol : word) {
    in.check(32 <= static_cast<int>(symbol) && static_cast<int>(symbol) <= 126, "请对照题目限定的字符范围输入。"s);
}
return s.exist(board, word);
