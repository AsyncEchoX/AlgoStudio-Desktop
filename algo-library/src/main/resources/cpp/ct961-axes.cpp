class Solution {
public:
    int findPaths(int m, int n, int maxMove, int startRow, int startColumn) { // @5
        int mod = 1000000007; // @6
        vector<vector<int>> stay(2, vector<int>(maxMove + 1)); // @7
        for (int axis = 0; axis < 2; ++axis) { // @8
            int size = axis == 0 ? m : n; // @9
            int start = axis == 0 ? startRow : startColumn; // @10
            vector<int> row(size); // @11
            row[start] = 1; // @12
            stay[axis][0] = 1; // @13
            for (int d = 1; d <= maxMove; ++d) { // @14
                vector<int> next(size); // @15
                for (int j = 0; j < size; ++j) { // @16
                    if (j > 0) { // @17
                        next[j] = row[j - 1]; // @18
                    }
                    if (j + 1 < size) { // @20
                        next[j] = (next[j] + row[j + 1]) % mod; // @21
                    }
                    stay[axis][d] = (stay[axis][d] + next[j]) % mod; // @23
                }
                row = next; // @25
            }
        }
        vector<long long> choose(maxMove + 1); // @28
        choose[0] = 1; // @29
        long long prev = 1; // @30
        long long total = 0; // @31
        for (int d = 1; d <= maxMove; ++d) { // @32
            for (int i = d; i > 0; --i) { // @33
                choose[i] = (choose[i] + choose[i - 1]) % mod; // @34
            }
            long long inside = 0; // @36
            for (int i = 0; i <= d; ++i) { // @37
                long long part = choose[i] * stay[0][i] % mod; // @38
                inside = (inside + part * stay[1][d - i]) % mod; // @39
            }
            total = (total + 4 * prev - inside + mod) % mod; // @41
            prev = inside; // @42
        }
        return int(total); // @44
    }
};
%%
int a=in.range(in.num(),1,50);
int b=in.range(in.num(),1,50);
int c=in.range(in.num(),0,50);
int d=in.range(in.num(),0,49);
int e=in.range(in.num(),0,49);
in.range(d,0,a-1); in.range(e,0,b-1);
return s.findPaths(a, b, c, d, e);
