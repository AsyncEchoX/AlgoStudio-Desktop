class Solution {
public:
    int maxKilledEnemies(vector<vector<char>>& board) { // @5
        int m = int(board.size()); // @6
        int n = int(board[0].size()); // @7
        int best = 0; // @8
        vector<int> delta = {-1, 0, 1, 0, -1}; // @9
        for (int r = 0; r < m; ++r) { // @10
            for (int c = 0; c < n; ++c) { // @11
                if (board[r][c] == '0') { // @12
                    int hits = 0; // @13
                    for (int d = 0; d < 4; ++d) { // @14
                        int u = r + delta[d]; // @15
                        int v = c + delta[d + 1]; // @16
                        while (u >= 0 && u < m && v >= 0 && v < n && board[u][v] != 'W') { // @17
                            if (board[u][v] == 'E') { // @18
                                hits += 1; // @19
                            }
                            u += delta[d]; // @21
                            v += delta[d + 1]; // @22
                        }
                    }
                    best = max(best, hits); // @25
                }
            }
        }
        return best; // @29
    }
};
%%
auto a=in.chars();
in.check(int(a.size()) >= 1 && int(a.size()) <= 8 && int(a[0].size()) <= 8,"地图尺寸无效。");
vector<int> counts(128);
for(auto& row:a) for(char c:row) {in.check(string("WE0").find(c)!=string::npos,"地图字符无效。"); counts[(unsigned char)c]++;}



return s.maxKilledEnemies(a);
