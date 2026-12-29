class Solution {
public:
    bool isRectangleCover(vector<vector<int>>& rectangles) { // @5
        int n = int(rectangles.size()); // @6
        int x1 = rectangles[0][0]; // @7
        int y1 = rectangles[0][1]; // @8
        int x2 = rectangles[0][2]; // @9
        int y2 = rectangles[0][3]; // @10
        int area = 0; // @11
        for (int i = 0; i < n; ++i) { // @12
            const auto& a = rectangles[i]; // @13
            x1 = min(x1, a[0]); // @14
            y1 = min(y1, a[1]); // @15
            x2 = max(x2, a[2]); // @16
            y2 = max(y2, a[3]); // @17
            area += (a[2] - a[0]) * (a[3] - a[1]); // @18
            for (int j = 0; j < i; ++j) { // @19
                const auto& b = rectangles[j]; // @20
                int w = min(a[2], b[2]) - max(a[0], b[0]); // @21
                int h = min(a[3], b[3]) - max(a[1], b[1]); // @22
                if (w > 0 && h > 0) { // @23
                    return false; // @24
                }
            }
        }
        int bound = (x2 - x1) * (y2 - y1); // @28
        return area == bound; // @29
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 16 && a[0].size() <= 16, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, -30, 30);
in.check(a[0].size()==4,"需要四个坐标。"); for(auto& r:a) in.check(r[0]<r[2] && r[1]<r[3],"坐标无效。");
return s.isRectangleCover(a);
