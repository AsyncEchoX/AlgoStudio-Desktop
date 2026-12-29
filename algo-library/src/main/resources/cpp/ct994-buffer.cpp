class Solution {
public:
    vector<vector<int>> gameOfLife(vector<vector<int>>& board) { // @5
        int m = int(board.size()); // @6
        int n = int(board[0].size()); // @7
        vector<vector<int>> after(m, vector<int>(n)); // @8
        for (int r = 0; r < m; ++r) { // @9
            for (int c = 0; c < n; ++c) { // @10
                int live = 0; // @11
                for (int u = r - 1; u < r + 2; ++u) { // @12
                    for (int v = c - 1; v < c + 2; ++v) { // @13
                        if (u >= 0 && u < m && v >= 0 && v < n && (u != r || v != c)) { // @14
                            live += board[u][v]; // @15
                        }
                    }
                }
                if (live == 3 || (live == 2 && board[r][c] == 1)) { // @19
                    after[r][c] = 1; // @20
                }
            }
        }
        for (int r = 0; r < m; ++r) { // @24
            for (int c = 0; c < n; ++c) { // @25
                board[r][c] = after[r][c]; // @26
            }
        }
        return board; // @29
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 6 && a[0].size() <= 6, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
return s.gameOfLife(a);
