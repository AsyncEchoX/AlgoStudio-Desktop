class Solution {
public:
    vector<double> intersection(vector<vector<int>>& p) { // @5
        int n = int(p.size()); // @6
        int dx = p[1][0] - p[0][0]; // @7
        int dy = p[1][1] - p[0][1]; // @8
        int ex = p[3][0] - p[2][0]; // @9
        int ey = p[3][1] - p[2][1]; // @10
        int den = dx * ey - dy * ex; // @11
        if (den != 0) { // @12
            int hx = p[2][0] - p[0][0]; // @13
            int hy = p[2][1] - p[0][1]; // @14
            int t = hx * ey - hy * ex; // @15
            int u = hx * dy - hy * dx; // @16
            int low = min(0, den); // @17
            int high = max(0, den); // @18
            if (t < low || t > high || u < low || u > high) { // @19
                return {}; // @20
            }
            double x = (1.0 * p[0][0] * den + 1.0 * dx * t) / den + 0.0; // @22
            double y = (1.0 * p[0][1] * den + 1.0 * dy * t) / den + 0.0; // @23
            return {x, y}; // @24
        }
        int best = -1; // @26
        for (int i = 0; i < n; ++i) { // @27
            int j = i < 2 ? 2 : 0; // @28
            int x = p[i][0]; // @29
            int y = p[i][1]; // @30
            int cross = (x - p[j][0]) * (p[j+1][1] - p[j][1]) - (y - p[j][1]) * (p[j+1][0] - p[j][0]); // @31
            bool inX = (x - p[j][0]) * (x - p[j+1][0]) <= 0; // @32
            bool inY = (y - p[j][1]) * (y - p[j+1][1]) <= 0; // @33
            if (cross == 0 && inX && inY) { // @34
                if (best < 0 || x < p[best][0] || (x == p[best][0] && y < p[best][1])) { // @35
                    best = i; // @36
                }
            }
        }
        if (best < 0) { // @40
            return {}; // @41
        }
        return {double(p[best][0]), double(p[best][1])}; // @43
    }
};
%%
auto p=in.grid();
in.check(int(p.size())>=4 && int(p.size())<=4 && (int(p.size())==0 || int(p[0].size())==2),"数据尺寸无效。");
for(auto& row:p) for(int x:row) in.range(x,-10000,10000);

return s.intersection(p);
