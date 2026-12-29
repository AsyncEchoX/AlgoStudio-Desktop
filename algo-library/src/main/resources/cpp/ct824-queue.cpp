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
        deque<int> q; // @14
        board[x][y] = 'B'; // @15
        q.push_back(x * n + y); // @16
        while (!q.empty()) { // @17
            int id = q.front(); q.pop_front(); // @18
            int r = id / n; // @19
            int c = id % n; // @20
            int count = 0; // @21
            for (int a = r - 1; a < r + 2; ++a) { // @22
                for (int b = c - 1; b < c + 2; ++b) { // @23
                    if (a >= 0 && a < m && b >= 0 && b < n && (a != r || b != c)) { // @24
                        if (board[a][b] == 'M') { // @25
                            count += 1; // @26
                        }
                    }
                }
            }
            if (count > 0) { // @31
                board[r][c] = char('0' + count); // @32
            }
            else { // @34
                for (int a = r - 1; a < r + 2; ++a) { // @35
                    for (int b = c - 1; b < c + 2; ++b) { // @36
                        if (a >= 0 && a < m && b >= 0 && b < n && (a != r || b != c)) { // @37
                            if (board[a][b] == 'E') { // @38
                                board[a][b] = 'B'; // @39
                                q.push_back(a * n + b); // @40
                            }
                        }
                    }
                }
            }
        }
        return board; // @47
    }
};
%%
auto a=in.chars();auto c=in.ints();
in.check(int(a.size()) >= 1 && int(a.size()) <= 6 && int(a[0].size()) <= 6 && int(c.size()) == 2,"棋盘尺寸或点击格式无效。");
for(auto& row:a)for(char x:row)in.check(string("MEB12345678").find(x)!=string::npos,"棋盘字符无效。");
int r=in.range(c[0],0,int(a.size())-1),k=in.range(c[1],0,int(a[0].size())-1);
in.check(a[r][k] == 'E' || a[r][k] == 'M',"只能点击未揭示的位置。");
return s.updateBoard(a,c);
