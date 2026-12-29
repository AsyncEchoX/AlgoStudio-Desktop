class Solution {
public:
    vector<double> intersection(vector<vector<int>>& p) { // @5
        int n = int(p.size()); // @6
        int a = p[1][1] - p[0][1]; // @7
        int b = p[0][0] - p[1][0]; // @8
        int c = a * p[0][0] + b * p[0][1]; // @9
        int d = p[3][1] - p[2][1]; // @10
        int e = p[2][0] - p[3][0]; // @11
        int g = d * p[2][0] + e * p[2][1]; // @12
        int det = a * e - b * d; // @13
        if (det != 0) { // @14
            double x = (1.0 * c * e - 1.0 * b * g) / det + 0.0; // @15
            double y = (1.0 * a * g - 1.0 * c * d) / det + 0.0; // @16
            for (int i = 0; i < 2; ++i) { // @17
                int j = i * 2; // @18
                if (x < min(p[j][0], p[j + 1][0]) || x > max(p[j][0], p[j + 1][0])) { // @19
                    return {}; // @20
                }
                if (y < min(p[j][1], p[j + 1][1]) || y > max(p[j][1], p[j + 1][1])) { // @22
                    return {}; // @23
                }
            }
            return {x, y}; // @26
        }
        int best = -1; // @28
        for (int i = 0; i < n; ++i) { // @29
            int j = i < 2 ? 2 : 0; // @30
            int x = p[i][0]; // @31
            int y = p[i][1]; // @32
            int cross = (x - p[j][0]) * (p[j+1][1] - p[j][1]) - (y - p[j][1]) * (p[j+1][0] - p[j][0]); // @33
            bool inX = (x - p[j][0]) * (x - p[j+1][0]) <= 0; // @34
            bool inY = (y - p[j][1]) * (y - p[j+1][1]) <= 0; // @35
            if (cross == 0 && inX && inY) { // @36
                if (best < 0 || x < p[best][0] || (x == p[best][0] && y < p[best][1])) { // @37
                    best = i; // @38
                }
            }
        }
        if (best < 0) { // @42
            return {}; // @43
        }
        return {double(p[best][0]), double(p[best][1])}; // @45
    }
};
%%
auto p=in.grid();
in.check(int(p.size())>=4 && int(p.size())<=4 && (int(p.size())==0 || int(p[0].size())==2),"数据尺寸无效。");
for(auto& row:p) for(int x:row) in.range(x,-10000,10000);

return s.intersection(p);
