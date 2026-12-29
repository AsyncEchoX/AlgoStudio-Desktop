class Solution {
public:
    bool containsPoint(vector<vector<int>>& p) { // @5
        int area = (p[1][0] - p[0][0]) * (p[2][1] - p[0][1]) - (p[1][1] - p[0][1]) * (p[2][0] - p[0][0]); // @6
        if (area == 0) { // @7
            return false; // @8
        }
        for (int i = 0; i < 3; ++i) { // @10
            int j = (i + 1) % 3; // @11
            int dx = p[j][0] - p[i][0]; // @12
            int dy = p[j][1] - p[i][1]; // @13
            int cross = dx * (p[3][1] - p[i][1]) - dy * (p[3][0] - p[i][0]); // @14
            if (cross != 0 && (cross > 0) != (area > 0)) { // @15
                return false; // @16
            }
        }
        return true; // @19
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 4 && a[0].size() <= 4, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, -10000, 10000);
in.check(a.size() == 4 && a[0].size() == 2, "请输入四对坐标。");
return s.containsPoint(a);
