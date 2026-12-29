class Solution {
public:
    int countBattleships(vector<vector<char>>& board) { // @5
        int m = int(board.size()); // @6
        int n = int(board[0].size()); // @7
        int ans = 0; // @8
        vector<int> delta = {-1, 0, 1, 0, -1}; // @9
        vector<vector<int>> seen(m, vector<int>(n)); // @10
        deque<int> q; // @11
        for (int i = 0; i < m; ++i) { // @12
            for (int j = 0; j < n; ++j) { // @13
                if (board[i][j] == 'X' && seen[i][j] == 0) { // @14
                    ans += 1; // @15
                    seen[i][j] = 1; // @16
                    q.push_back(i * n + j); // @17
                    while (!q.empty()) { // @18
                        int id = q.front(); q.pop_front(); // @19
                        int r = id / n; // @20
                        int c = id % n; // @21
                        for (int d = 0; d < 4; ++d) { // @22
                            int u = r + delta[d]; // @23
                            int v = c + delta[d + 1]; // @24
                            if (u >= 0 && u < m && v >= 0 && v < n) { // @25
                                if (board[u][v] == 'X' && seen[u][v] == 0) { // @26
                                    seen[u][v] = 1; // @27
                                    q.push_back(u * n + v); // @28
                                }
                            }
                        }
                    }
                }
            }
        }
        return ans; // @36
    }
};
%%
auto a=in.chars();
in.check(int(a.size()) >= 1 && int(a.size()) <= 8 && int(a[0].size()) <= 8,"甲板尺寸无效。");
int m=int(a.size()),n=int(a[0].size());
for(int i=0;i<m;i++)for(int j=0;j<n;j++){char c=a[i][j];

in.check(c=='X' || c=='.',"甲板标志无效。");
bool h=(j>0&&a[i][j-1]=='X')||(j+1<n&&a[i][j+1]=='X');
bool v=(i>0&&a[i-1][j]=='X')||(i+1<m&&a[i+1][j]=='X');
in.check(c!='X'||!h||!v,"战舰不能弯折。");}
return s.countBattleships(a);
