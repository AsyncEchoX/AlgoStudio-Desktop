class Solution {
public:
    int findMinArrowShots(vector<vector<int>>& points) { // @5
        if (int(points.size()) == 0) { // @6
            return 0; // @7
        }
        stable_sort(points.begin(), points.end(), [](const auto& x, const auto& y) { return x[0] < y[0]; }); // @9
        int groups = 1; // @10
        int right = points[0][1]; // @11
        for (int i = 1; i < int(points.size()); ++i) { // @12
            if (points[i][0] > right) { // @13
                groups += 1; // @14
                right = points[i][1]; // @15
            } else { // @16
                right = std::min(right, points[i][1]); // @17
            }
        }
        return groups; // @20
    }
};
%%
auto points = in.grid();
in.check(int(points.size()) <= 48, "最多 48 组端点。"s);
for (const auto& point : points) {
    in.check(int(point.size()) == 2 && point[0] < point[1], "每组输入严格递增的两个端点。"s);
}
return s.findMinArrowShots(points);
