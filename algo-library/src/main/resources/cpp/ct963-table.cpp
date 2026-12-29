class Solution {
public:
    vector<int> pathsWithMaxScore(vector<vector<char>>& board) { // @5
        int n = int(board.size()); // @6
        int mod = 1000000007; // @7
        vector<vector<int>> score(n, vector<int>(n)); // @8
        vector<vector<int>> ways(n, vector<int>(n)); // @9
        for (int i = 0; i < n; ++i) { // @10
            fill(score[i].begin(), score[i].end(), -1); // @11
        }
        score[n - 1][n - 1] = 0; // @13
        ways[n - 1][n - 1] = 1; // @14
        for (int i = 0; i < n; ++i) { // @15
            int r = n - 1 - i; // @16
            for (int j = 0; j < n; ++j) { // @17
                int c = n - 1 - j; // @18
                char ch = board[r][c]; // @19
                if (ch != 'X' && ch != 'S') { // @20
                    int value = ch == 'E' ? 0 : ch - '0'; // @21
                    for (int d = 0; d < 3; ++d) { // @22
                        int a = r + (d == 0 ? 0 : 1); // @23
                        int b = c + (d == 1 ? 0 : 1); // @24
                        if (a < n && b < n && score[a][b] >= 0) { // @25
                            int cand = score[a][b] + value; // @26
                            if (cand > score[r][c]) { // @27
                                score[r][c] = cand; // @28
                                ways[r][c] = 0; // @29
                            }
                            if (cand == score[r][c]) { // @31
                                ways[r][c] = (ways[r][c] + ways[a][b]) % mod; // @32
                            }
                        }
                    }
                }
            }
        }
        return {max(0, score[0][0]), ways[0][0]}; // @39
    }
};
%%
auto a=in.chars();
in.check(int(a.size()) >= 2 && int(a.size()) <= 7 && int(a.size()) == int(a[0].size()),"棋盘应为方阵。");
int n=int(a.size());
for(int i=0;i<n;i++)for(int j=0;j<n;j++){char c=a[i][j];in.check(i+j==0?c=='E':i+j==2*n-2?c=='S':string("X123456789").find(c)!=string::npos,"棋盘标记错误。");}

return s.pathsWithMaxScore(a);
