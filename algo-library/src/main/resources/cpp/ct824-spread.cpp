class Solution {
public:
    vector<vector<char>> updateBoard(vector<vector<char>>& board, vector<int>& click) { // @5
        int m = int(board.size()); // @6
        int n = int(board[0].size()); // @7
        int x = click[0]; // @8
        int y = click[1]; // @9
        if (board[x][y] == 'M') { // @10
            board[x][y] = 'X'; // @11
            return board; // @12
        }
        vector<vector<int>> mines(m, vector<int>(n)); // @14
        for (int r = 0; r < m; ++r) { // @15
            for (int c = 0; c < n; ++c) { // @16
                if (board[r][c] == 'M') { // @17
                    for (int a = r - 1; a < r + 2; ++a) { // @18
                        for (int b = c - 1; b < c + 2; ++b) { // @19
                            if (a >= 0 && a < m && b >= 0 && b < n && (a != r || b != c)) { // @20
                                mines[a][b] += 1; // @21
                            }
                        }
                    }
                }
            }
        }
        vector<vector<int>> open(m, vector<int>(n)); // @28
        open[x][y] = 1; // @29
        bool changed = true; // @30
        while (changed) { // @31
            changed = false; // @32
            for (int r = 0; r < m; ++r) { // @33
                for (int c = 0; c < n; ++c) { // @34
                    if (open[r][c] == 1 && board[r][c] == 'E') { // @35
                        changed = true; // @36
                        int count = mines[r][c]; // @37
                        if (count > 0) { // @38
                            board[r][c] = char('0' + count); // @39
                        }
                        else { // @41
                            board[r][c] = 'B'; // @42
                            for (int a = r - 1; a < r + 2; ++a) { // @43
                                for (int b = c - 1; b < c + 2; ++b) { // @44
                                    if (a >= 0 && a < m && b >= 0 && b < n && (a != r || b != c)) { // @45
                                        if (board[a][b] == 'E') { // @46
                                            open[a][b] = 1; // @47
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
        return board; // @57
    }
};
%%
auto a=in.chars();auto c=in.ints();
in.check(int(a.size()) >= 1 && int(a.size()) <= 6 && int(a[0].size()) <= 6 && int(c.size()) == 2,"棋盘尺寸或点击格式无效。");
for(auto& row:a)for(char x:row)in.check(string("MEB12345678").find(x)!=string::npos,"棋盘字符无效。");
int r=in.range(c[0],0,int(a.size())-1),k=in.range(c[1],0,int(a[0].size())-1);
in.check(a[r][k] == 'E' || a[r][k] == 'M',"只能点击未揭示的位置。");
return s.updateBoard(a,c);
