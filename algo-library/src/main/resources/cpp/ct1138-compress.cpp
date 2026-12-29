class Solution {
public:
    int maxCount(int m, int n, vector<vector<int>>& ops) { // @5
        int k = int(ops.size()); // @6
        int size = k + 2; // @7
        vector<int> xs(size); // @8
        vector<int> ys(size); // @9
        xs[k + 1] = m; // @10
        ys[k + 1] = n; // @11
        for (int i = 0; i < k; ++i) { // @12
            xs[i + 1] = ops[i][0]; // @13
            ys[i + 1] = ops[i][1]; // @14
        }
        sort(xs.begin(), xs.end()); // @16
        sort(ys.begin(), ys.end()); // @17
        vector<vector<int>> diff(size, vector<int>(size)); // @18
        for (auto& p : ops) { // @19
            int x = 0; // @20
            int y = 0; // @21
            while (xs[x] < p[0]) { // @22
                x += 1; // @23
            }
            while (ys[y] < p[1]) { // @25
                y += 1; // @26
            }
            diff[0][0] += 1; // @28
            diff[x][0] -= 1; // @29
            diff[0][y] -= 1; // @30
            diff[x][y] += 1; // @31
        }
        int best = -1; // @33
        int area = 0; // @34
        for (int r = 0; r < size - 1; ++r) { // @35
            for (int c = 0; c < size - 1; ++c) { // @36
                if (r > 0) { // @37
                    diff[r][c] += diff[r - 1][c]; // @38
                }
                if (c > 0) { // @40
                    diff[r][c] += diff[r][c - 1]; // @41
                }
                if (r > 0 && c > 0) { // @43
                    diff[r][c] -= diff[r - 1][c - 1]; // @44
                }
                int block = (xs[r + 1] - xs[r]) * (ys[c + 1] - ys[c]); // @46
                if (block > 0) { // @47
                    int value = diff[r][c]; // @48
                    if (value > best) { // @49
                        best = value; // @50
                        area = 0; // @51
                    }
                    if (value == best) { // @53
                        area += block; // @54
                    }
                }
            }
        }
        return area; // @59
    }
};
%%
int m=in.range(in.num(),1,40000);
int n=in.range(in.num(),1,40000);
auto a=in.grid();
in.check(int(a.size())>=0 && int(a.size())<=20 && (int(a.size())==0 || int(a[0].size())==2),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,1,40000);

for(auto& p:a)in.check(p[0]<=m&&p[1]<=n,"操作越界。");
return s.maxCount(m,n,a);
