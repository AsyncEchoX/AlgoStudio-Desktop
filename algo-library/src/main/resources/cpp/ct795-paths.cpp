class Solution {
public:
    double knightProbability(int n, int k, int row, int column) { // @5
        int cells = n * n; // @6
        vector<int> dr = {1, 1, -1, -1, 2, 2, -2, -2}; // @7
        vector<int> dc = {2, -2, 2, -2, 1, -1, 1, -1}; // @8
        vector<int> ways(cells); // @9
        ways[row * n + column] = 1; // @10
        int all = 1; // @11
        for (int t = 0; t < k; ++t) { // @12
            vector<int> next(cells); // @13
            for (int pos = 0; pos < cells; ++pos) { // @14
                int r = pos / n; // @15
                int c = pos % n; // @16
                for (int d = 0; d < 8; ++d) { // @17
                    int a = r + dr[d]; // @18
                    int b = c + dc[d]; // @19
                    if (a >= 0 && a < n && b >= 0 && b < n) { // @20
                        next[a * n + b] += ways[pos]; // @21
                    }
                }
            }
            ways = next; // @25
            all *= 8; // @26
        }
        int valid = 0; // @28
        for (int i = 0; i < cells; ++i) { // @29
            valid += ways[i]; // @30
        }
        return double(valid) / all; // @32
    }
};
%%
int n=in.range(in.num(),1,6);
int k=in.range(in.num(),0,5);
int row=in.range(in.num(),0,n-1);
int column=in.range(in.num(),0,n-1);
return s.knightProbability(n,k,row,column);
