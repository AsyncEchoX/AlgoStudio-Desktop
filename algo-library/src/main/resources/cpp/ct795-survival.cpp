class Solution {
public:
    double knightProbability(int n, int k, int row, int column) { // @5
        int cells = n * n; // @6
        vector<int> dr = {1, 1, -1, -1, 2, 2, -2, -2}; // @7
        vector<int> dc = {2, -2, 2, -2, 1, -1, 1, -1}; // @8
        vector<double> prob(cells); // @9
        fill(prob.begin(), prob.end(), 1.0); // @10
        for (int t = 0; t < k; ++t) { // @11
            vector<double> next(cells); // @12
            for (int pos = 0; pos < cells; ++pos) { // @13
                int r = pos / n; // @14
                int c = pos % n; // @15
                for (int d = 0; d < 8; ++d) { // @16
                    int a = r + dr[d]; // @17
                    int b = c + dc[d]; // @18
                    if (a >= 0 && a < n && b >= 0 && b < n) { // @19
                        next[pos] += prob[a * n + b] / 8.0; // @20
                    }
                }
            }
            prob = next; // @24
        }
        return prob[row * n + column]; // @26
    }
};
%%
int n=in.range(in.num(),1,6);
int k=in.range(in.num(),0,5);
int row=in.range(in.num(),0,n-1);
int column=in.range(in.num(),0,n-1);
return s.knightProbability(n,k,row,column);
