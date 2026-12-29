class Solution {
public:
    int findMinArrowShots(vector<vector<int>>& points) { // @5
        stable_sort(points.begin(), points.end(), [](const auto& x, const auto& y) { return x[1] < y[1]; }); // @6
        int arrows = 0; // @7
        int shot = 0; // @8
        for (const auto& point : points) { // @9
            if (arrows == 0 || point[0] > shot) { // @10
                arrows += 1; // @11
                shot = point[1]; // @12
            }
        }
        return arrows; // @15
    }
};
%%
auto points = in.grid();
in.check(int(points.size()) <= 48, "最多 48 组端点。"s);
for (const auto& point : points) {
    in.check(int(point.size()) == 2 && point[0] < point[1], "每组输入严格递增的两个端点。"s);
}
return s.findMinArrowShots(points);
