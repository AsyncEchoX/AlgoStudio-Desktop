class Solution {
public:
    vector<vector<int>> matrixReshape(vector<vector<int>>& a, int r, int c) { // @5
        int m = int(a.size()); // @6
        int n = int(a[0].size()); // @7
        if (m * n != r * c) { // @8
            return a; // @9
        }
        vector<vector<int>> out(r, vector<int>(c)); // @11
        for (int i = 0; i < m * n; ++i) { // @12
            int x = i / c; // @13
            int y = i % c; // @14
            out[x][y] = a[i / n][i % n]; // @15
        }
        return out; // @17
    }
};
%%
auto a=in.grid();
in.check(int(a.size()) >= 1 && int(a.size()) <= 8 && int(a[0].size()) <= 8,"矩阵尺寸无效。");
int r=in.range(in.num(),1,8),c=in.range(in.num(),1,8);
return s.matrixReshape(a,r,c);
