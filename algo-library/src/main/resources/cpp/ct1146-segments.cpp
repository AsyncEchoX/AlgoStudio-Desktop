class Solution {
public:
    int maxKilledEnemies(vector<vector<char>>& board) { // @5
        int m = int(board.size()); // @6
        int n = int(board[0].size()); // @7
        int best = 0; // @8
        vector<int> col(n); // @9
        for (int r = 0; r < m; ++r) { // @10
            int row = 0; // @11
            for (int c = 0; c < n; ++c) { // @12
                if (c == 0 || board[r][c - 1] == 'W') { // @13
                    row = 0; // @14
                    int j = c; // @15
                    while (j < n && board[r][j] != 'W') { // @16
                        if (board[r][j] == 'E') { // @17
                            row += 1; // @18
                        }
                        j += 1; // @20
                    }
                }
                if (r == 0 || board[r - 1][c] == 'W') { // @23
                    col[c] = 0; // @24
                    int i = r; // @25
                    while (i < m && board[i][c] != 'W') { // @26
                        if (board[i][c] == 'E') { // @27
                            col[c] += 1; // @28
                        }
                        i += 1; // @30
                    }
                }
                if (board[r][c] == '0') { // @33
                    best = max(best, row + col[c]); // @34
                }
            }
        }
        return best; // @38
    }
};
%%
auto a=in.chars();
in.check(int(a.size()) >= 1 && int(a.size()) <= 8 && int(a[0].size()) <= 8,"地图尺寸无效。");
vector<int> counts(128);
for(auto& row:a) for(char c:row) {in.check(string("WE0").find(c)!=string::npos,"地图字符无效。"); counts[(unsigned char)c]++;}



return s.maxKilledEnemies(a);
