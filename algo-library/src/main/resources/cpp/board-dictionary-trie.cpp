class Solution {
public:
    vector<string> findWords(vector<vector<char>>& board, vector<string>& words) { // @5
        vector<unordered_map<char, int>> children = vector<unordered_map<char, int>>(); // @6
        vector<int> ends = vector<int>(); // @7
        children.push_back(unordered_map<char, int>()); // @8
        ends.push_back(-1); // @9
        for (int i = 0; i < int(words.size()); ++i) { // @10
            int node = 0; // @11
            for (char ch : words[i]) { // @12
                if (!children[node].contains(ch)) { // @13
                    children[node][ch] = int(children.size()); // @14
                    children.push_back(unordered_map<char, int>()); // @15
                    ends.push_back(-1); // @16
                }
                node = children[node][ch]; // @18
            }
            ends[node] = i; // @20
        }
        vector<bool> found = vector<bool>(int(words.size())); // @22
        vector<int> dirs = vector<int>{1, 0, -1, 0, 1}; // @23
        for (int r = 0; r < int(board.size()); ++r) { // @24
            for (int c = 0; c < int(board[0].size()); ++c) { // @25
                if (children[0].contains(board[r][c])) { // @26
                    visit(board, r, c, 0, children, ends, found, dirs); // @27
                }
            }
        }
        vector<string> result = vector<string>(); // @31
        for (int i = 0; i < int(words.size()); ++i) { // @32
            if (bool(found[i])) { // @33
                result.push_back(words[i]); // @34
            }
        }
        return result; // @37
    }

    void visit(vector<vector<char>>& board, int r, int c, int parent, vector<unordered_map<char, int>>& children, vector<int>& ends, vector<bool>& found, vector<int>& dirs) { // @40
        char ch = board[r][c]; // @41
        int node = children[parent][ch]; // @42
        if (ends[node] >= 0) { // @43
            found[ends[node]] = true; // @44
            ends[node] = -1; // @45
        }
        board[r][c] = '*'; // @47
        for (int d = 0; d < 4; ++d) { // @48
            int x = r + dirs[d]; // @49
            int y = c + dirs[d + 1]; // @50
            if ((0 <= x && x < int(board.size())) && (0 <= y && y < int(board[0].size())) && children[node].contains(board[x][y])) { // @51
                visit(board, x, y, node, children, ends, found, dirs); // @52
            }
        }
        board[r][c] = ch; // @55
        if (int(children[node].size()) == 0) { // @56
            children[parent].erase(ch); // @57
        }
        return; // @59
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
