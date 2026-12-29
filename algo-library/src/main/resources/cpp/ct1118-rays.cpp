class Solution {
public:
    int numRookCaptures(vector<vector<char>>& board) { // @5
        int m = int(board.size()); // @6
        int n = int(board[0].size()); // @7
        int ans = 0; // @8
        int r = 0; // @9
        int c = 0; // @10
        for (int i = 0; i < m; ++i) { // @11
            for (int j = 0; j < n; ++j) { // @12
                if (board[i][j] == 'R') { // @13
                    r = i; // @14
                    c = j; // @15
                }
            }
        }
        vector<int> delta = {-1, 0, 1, 0, -1}; // @19
        for (int d = 0; d < 4; ++d) { // @20
            int u = r + delta[d]; // @21
            int v = c + delta[d + 1]; // @22
            while (u >= 0 && u < m && v >= 0 && v < n) { // @23
                if (board[u][v] == 'p') { // @24
                    ans += 1; // @25
                }
                if (board[u][v] != '.') { // @27
                    break; // @28
                }
                u += delta[d]; // @30
                v += delta[d + 1]; // @31
            }
        }
        return ans; // @34
    }
};
%%
auto a=in.chars();
in.check(int(a.size()) >= 1 && int(a.size()) <= 8 && int(a[0].size()) <= 8,"地图尺寸无效。");
vector<int> counts(128);
for(auto& row:a) for(char c:row) {in.check(string(".RBp").find(c)!=string::npos,"地图字符无效。"); counts[(unsigned char)c]++;}



in.check(counts[82] == 1,"特殊位置必须各有一个。");
in.check(int(a.size()) == 8 && int(a[0].size()) == 8,"棋盘尺寸须为八行八列。");
return s.numRookCaptures(a);
