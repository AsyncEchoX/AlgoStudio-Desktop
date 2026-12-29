class Solution {
public:
    int countBattleships(vector<vector<char>>& board) { // @5
        int m = int(board.size()); // @6
        int n = int(board[0].size()); // @7
        int ans = 0; // @8
        for (int r = 0; r < m; ++r) { // @9
            for (int c = 0; c < n; ++c) { // @10
                if (board[r][c] == 'X') { // @11
                    bool above = r > 0 && board[r - 1][c] == 'X'; // @12
                    bool left = c > 0 && board[r][c - 1] == 'X'; // @13
                    if (above == false && left == false) { // @14
                        ans += 1; // @15
                    }
                }
            }
        }
        return ans; // @20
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
