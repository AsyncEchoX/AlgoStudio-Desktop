class Solution {
public:
    vector<string> findWords(vector<vector<char>>& board, vector<string>& words) { // @5
        vector<string> result = vector<string>(); // @6
        vector<int> dirs = vector<int>{1, 0, -1, 0, 1}; // @7
        for (const auto& word : words) { // @8
            bool found = false; // @9
            for (int r = 0; r < int(board.size()); ++r) { // @10
                for (int c = 0; c < int(board[0].size()); ++c) { // @11
                    if (board[r][c] == word[0]) { // @12
                        found = search(board, r, c, word, 0, dirs); // @13
                        if (found) { // @14
                            break; // @15
                        }
                    }
                }
                if (found) { // @19
                    break; // @20
                }
            }
            if (found) { // @23
                result.push_back(word); // @24
            }
        }
        return result; // @27
    }

    bool search(vector<vector<char>>& board, int r, int c, const string& word, int pos, vector<int>& dirs) { // @30
        if (pos + 1 == int(word.size())) { // @31
            return true; // @32
        }
        board[r][c] = '*'; // @34
        bool found = false; // @35
        for (int d = 0; d < 4; ++d) { // @36
            int x = r + dirs[d]; // @37
            int y = c + dirs[d + 1]; // @38
            if ((0 <= x && x < int(board.size())) && (0 <= y && y < int(board[0].size())) && board[x][y] == word[pos + 1]) { // @39
                found = search(board, x, y, word, pos + 1, dirs); // @40
                if (found) { // @41
                    break; // @42
                }
            }
        }
        board[r][c] = word[pos]; // @46
        return found; // @47
    }
};
%%
auto board = in.chars();
auto words = in.words();
in.check((1 <= int(board.size()) && int(board.size()) <= 5) && (1 <= int(board[0].size()) && int(board[0].size()) <= 5), "网格宽高均为 1 至 5。"s);
for (const auto& rowIn : board) {
    for (char cIn : rowIn) {
        in.check('a' <= cIn && cIn <= 'z', "网格仅限小写字母。"s);
    }
}
in.check(int(words.size()) <= 8, "至多给出八个单词。"s);
unordered_set<string> seenIn = unordered_set<string>();
int totalIn = 0;
for (const auto& wordIn : words) {
    totalIn += int(wordIn.size());
    in.check((1 <= int(wordIn.size()) && int(wordIn.size()) <= 7) && totalIn <= 36 && !seenIn.contains(wordIn), "单词非空且不重复，每词最多七个字母，总长至多 36。"s);
    seenIn.insert(wordIn);
    for (char chIn : wordIn) {
        in.check('a' <= chIn && chIn <= 'z', "单词只含小写字母。"s);
    }
}
return s.findWords(board, words);
