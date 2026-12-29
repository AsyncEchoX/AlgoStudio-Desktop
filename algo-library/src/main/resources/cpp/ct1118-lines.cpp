class Solution {
public:
    int numRookCaptures(vector<vector<char>>& board) { // @5
        int m = int(board.size()); // @6
        int n = int(board[0].size()); // @7
        int ans = 0; // @8
        for (int axis = 0; axis < 2; ++axis) { // @9
            for (int i = 0; i < 8; ++i) { // @10
                char prev = '.'; // @11
                for (int j = 0; j < 8; ++j) { // @12
                    char cur = axis == 0 ? board[i][j] : board[j][i]; // @13
                    if (cur != '.') { // @14
                        if ((prev == 'R' && cur == 'p') || (prev == 'p' && cur == 'R')) { // @15
                            ans += 1; // @16
                        }
                        prev = cur; // @18
                    }
                }
            }
        }
        return ans; // @23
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
