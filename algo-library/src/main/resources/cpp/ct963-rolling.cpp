class Solution {
public:
    vector<int> pathsWithMaxScore(vector<vector<char>>& board) { // @5
        int n = int(board.size()); // @6
        int mod = 1000000007; // @7
        vector<int> old(n + 1); // @8
        fill(old.begin(), old.end(), -1); // @9
        vector<int> ways(n + 1); // @10
        for (int r = 0; r < n; ++r) { // @11
            vector<int> cur(n + 1); // @12
            fill(cur.begin(), cur.end(), -1); // @13
            vector<int> count(n + 1); // @14
            for (int j = 1; j < n + 1; ++j) { // @15
                char ch = board[r][j - 1]; // @16
                if (ch == 'E') { // @17
                    cur[j] = 0; // @18
                    count[j] = 1; // @19
                }
                else { // @21
                    int best = max(cur[j - 1], max(old[j - 1], old[j])); // @22
                    if (ch != 'X' && best >= 0) { // @23
                        int value = ch == 'S' ? 0 : ch - '0'; // @24
                        cur[j] = best + value; // @25
                        if (cur[j - 1] == best) { // @26
                            count[j] = count[j - 1]; // @27
                        }
                        if (old[j - 1] == best) { // @29
                            count[j] = (count[j] + ways[j - 1]) % mod; // @30
                        }
                        if (old[j] == best) { // @32
                            count[j] = (count[j] + ways[j]) % mod; // @33
                        }
                    }
                }
            }
            old = cur; // @38
            ways = count; // @39
        }
        return {max(0, old[n]), ways[n]}; // @41
    }
};
%%
auto a=in.chars();
in.check(int(a.size()) >= 2 && int(a.size()) <= 7 && int(a.size()) == int(a[0].size()),"棋盘应为方阵。");
int n=int(a.size());
for(int i=0;i<n;i++)for(int j=0;j<n;j++){char c=a[i][j];in.check(i+j==0?c=='E':i+j==2*n-2?c=='S':string("X123456789").find(c)!=string::npos,"棋盘标记错误。");}

return s.pathsWithMaxScore(a);
