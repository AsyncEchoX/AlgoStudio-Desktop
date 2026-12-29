class Solution {
public:
    vector<string> solve(vector<vector<char>>& board) { // @5
        vector<string> ans = vector<string>(); // @6
        if (int(board.size()) == 0) { // @7
            return ans; // @8
        }
        int m = int(board.size()); // @10
        int n = int(board[0].size()); // @11
        int outside = m * n; // @12
        vector<int> parent = vector<int>(outside + 1); // @13
        vector<int> size = vector<int>(outside + 1); // @14
        for (int i = 0; i < outside + 1; ++i) { // @15
            parent[i] = i; // @16
            size[i] = 1; // @17
        }
        for (int r = 0; r < m; ++r) { // @19
            for (int c = 0; c < n; ++c) { // @20
                if (board[r][c] != 'O') { // @21
                    continue; // @22
                }
                int pos = r * n + c; // @24
                if (r == 0 || r == m - 1 || c == 0 || c == n - 1) { // @25
                    unite(parent, size, pos, outside); // @26
                }
                if (r > 0 && board[r - 1][c] == 'O') { // @28
                    unite(parent, size, pos, pos - n); // @29
                }
                if (c > 0 && board[r][c - 1] == 'O') { // @31
                    unite(parent, size, pos, pos - 1); // @32
                }
            }
        }
        int safe = findRoot(parent, outside); // @36
        for (int i = 0; i < m; ++i) { // @37
            for (int j = 0; j < n; ++j) { // @38
                if (board[i][j] == 'O') { // @39
                    int leader = findRoot(parent, i * n + j); // @40
                    if (leader != safe) { // @41
                        board[i][j] = 'X'; // @42
                    }
                }
            }
            ans.push_back(string(board[i].begin(), board[i].end())); // @46
        }
        return ans; // @48
    }

    int findRoot(vector<int>& parent, int x) { // @51
        while (parent[x] != x) { // @52
            parent[x] = parent[parent[x]]; // @53
            x = parent[x]; // @54
        }
        return x; // @56
    }

    void unite(vector<int>& parent, vector<int>& size, int a, int b) { // @59
        int x = findRoot(parent, a); // @60
        int y = findRoot(parent, b); // @61
        if (x == y) { // @62
            return; // @63
        }
        if (size[x] < size[y]) { // @65
            parent[x] = y; // @66
            size[y] += size[x]; // @67
        } else { // @68
            parent[y] = x; // @69
            size[x] += size[y]; // @70
        }
        return; // @72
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
