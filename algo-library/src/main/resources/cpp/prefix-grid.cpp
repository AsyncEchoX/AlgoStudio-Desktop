class Solution {
public:
    long long sum(const vector<vector<int>>& a, int r1, int c1, int r2, int c2) { // @5
        int m = int(a.size()), n = m == 0 ? 0 : int(a[0].size()); // @6
        vector<vector<long long>> s(m + 1, vector<long long>(n + 1)); // @7
        for (int i = 1; i <= m; ++i) { // @8
            for (int j = 1; j <= n; ++j) { // @9
                long long overlap = s[i - 1][j - 1]; // @10
                s[i][j] = s[i - 1][j] + s[i][j - 1] - overlap + a[i - 1][j - 1]; // @11
            }
        }
        return s[r2][c2] - s[r1][c2] - s[r2][c1] + s[r1][c1]; // @14
    }
};
%%
auto a = in.grid();
auto p = in.ints();
int m = int(a.size()), n = m ? int(a[0].size()) : 0;
in.check(m <= 16 && n <= 16 && p.size() == 4 &&
    p[0] >= 0 && p[0] <= p[2] && p[2] <= m &&
    p[1] >= 0 && p[1] <= p[3] && p[3] <= n, "请检查矩形上下界");
return s.sum(a, p[0], p[1], p[2], p[3]);
