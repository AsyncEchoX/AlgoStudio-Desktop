class Solution {
public:
    const array<int, 5> dir = {-1, 0, 1, 0, -1}; // @5
    bool exist(const vector<vector<char>>& board, const string& word) { // @7
        if (word.empty()) { // @8
            return true; // @9
        }
        if (board.empty() || word.size() > board.size() * board[0].size()) { // @11
            return false; // @12
        }
        unordered_map<char, int> remaining; // @14 存放每种字母剩余的可用格数
        for (const auto& row : board) { // @15
            for (char ch : row) ++remaining[ch]; // @16 新字母的默认计数为 0
        }
        for (int i = 0; i < int(word.size()); ++i) { // @18
            char ch = word[i]; // @19
            int left = remaining[ch] - 1; // @20 若从未出现，当前字母的剩余量会变成 −1
            if (left < 0) { // @21
                return false; // @22
            }
            remaining[ch] = left; // @24
        }
        vector<vector<char>> used(board.size(), vector<char>(board[0].size(), false)); // @26 路径内的占用标记
        for (int r = 0; r < int(board.size()); ++r) { // @27
            for (int c = 0; c < int(board[0].size()); ++c) { // @28
                if (board[r][c] == word[0] && dfs(board, word, used, r, c, 0)) { // @29
                    return true; // @30
                }
            }
        }
        return false; // @34
    }
private:
    bool dfs(const vector<vector<char>>& a, const string& s, vector<vector<char>>& used, int r, int c, int k) { // @37
        used[r][c] = true; // @38
        bool found = k + 1 == int(s.size()); // @39
        for (int d = 0; d < 4 && !found; ++d) { // @40
            int x = r + dir[d], y = c + dir[d+1]; // @41
            if (x < 0 || x >= int(a.size()) || y < 0 || y >= int(a[0].size())) continue; // @42
            if (!used[x][y] && a[x][y] == s[k+1]) { // @43
                found = dfs(a, s, used, x, y, k + 1); // @44
            }
        }
        used[r][c] = false; // @47
        return found; // @48
    }
};
%%
auto board = in.chars();
auto word = in.line();
auto letter = [](char ch) { return ('a' <= ch && ch <= 'z') || ('A' <= ch && ch <= 'Z'); };
in.check(board.size() <= 5 && (board.empty() || board[0].size() <= 5), "网格最多 5 × 5");
in.check(word.size() <= 7 && all_of(word.begin(), word.end(), letter), "目标最多 7 个英文字母");
for (const auto& row : board) in.check(!row.empty() && row.size() == board[0].size() && all_of(row.begin(), row.end(), letter), "网格须等宽且仅含英文字母");
return s.exist(board, word);
