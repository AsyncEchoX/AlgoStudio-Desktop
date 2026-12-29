class Solution {
public:
    vector<vector<int>> matrixReshape(vector<vector<int>>& a, int r, int c) { // @5
        int m = int(a.size()); // @6
        int n = int(a[0].size()); // @7
        if (m * n != r * c) { // @8
            return a; // @9
        }
        vector<vector<int>> out(r, vector<int>(c)); // @11
        deque<int> q; // @12
        for (int i = 0; i < m; ++i) { // @13
            for (int j = 0; j < n; ++j) { // @14
                q.push_back(a[i][j]); // @15
            }
        }
        for (int i = 0; i < r; ++i) { // @18
            for (int j = 0; j < c; ++j) { // @19
                out[i][j] = q.front(); q.pop_front(); // @20
            }
        }
        return out; // @23
    }
};
%%
auto a=in.grid();
in.check(int(a.size()) >= 1 && int(a.size()) <= 8 && int(a[0].size()) <= 8,"矩阵尺寸无效。");
int r=in.range(in.num(),1,8),c=in.range(in.num(),1,8);
return s.matrixReshape(a,r,c);
