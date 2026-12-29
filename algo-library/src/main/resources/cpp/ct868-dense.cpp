class Solution {
public:
    vector<string> printKMoves(int k) { // @5
        int size = 2 * k + 1; // @6
        int r = k; // @7
        int c = k; // @8
        int d = 0; // @9
        string dirs = "RDLU"; // @10
        vector<int> dr = {0,1,0,-1}; // @11
        vector<int> dc = {1,0,-1,0}; // @12
        vector<vector<int>> board(size, vector<int>(size)); // @13
        vector<int> rows(k + 1); // @14
        vector<int> cols(k + 1); // @15
        rows[0] = r; // @16
        cols[0] = c; // @17
        for (int i = 0; i < k; ++i) { // @18
            if (board[r][c] == 1) { // @19
                board[r][c] = 0; // @20
                d = (d + 3) % 4; // @21
            }
            else { // @23
                board[r][c] = 1; // @24
                d = (d + 1) % 4; // @25
            }
            r += dr[d]; // @27
            c += dc[d]; // @28
            rows[i + 1] = r; // @29
            cols[i + 1] = c; // @30
        }
        int top = k; // @32
        int bottom = k; // @33
        int left = k; // @34
        int right = k; // @35
        for (int i = 0; i < k + 1; ++i) { // @36
            top = min(top, rows[i]); // @37
            bottom = max(bottom, rows[i]); // @38
            left = min(left, cols[i]); // @39
            right = max(right, cols[i]); // @40
        }
        vector<string> out; // @42
        for (int x = top; x < bottom + 1; ++x) { // @43
            string row; // @44
            for (int y = left; y < right + 1; ++y) { // @45
                char ch = '_'; // @46
                if (x == r && y == c) { // @47
                    ch = dirs[d]; // @48
                }
                else { // @50
                    if (board[x][y] == 1) { // @51
                        ch = 'X'; // @52
                    }
                }
                row.push_back(ch); // @55
            }
            out.push_back(row); // @57
        }
        return out; // @59
    }
};
%%
int k=in.range(in.num(),0,32);
return s.printKMoves(k);
