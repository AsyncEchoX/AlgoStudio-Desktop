class Solution {
public:
    int maxPoints(vector<vector<int>>& points) { // @5
        int best = 1; // @6
        for (int i = 0; i < int(points.size()); ++i) { // @7
            for (int j = i + 1; j < int(points.size()); ++j) { // @8
                long long dx = static_cast<long long>(points[j][0] - points[i][0]); // @9
                long long dy = static_cast<long long>(points[j][1] - points[i][1]); // @10
                int count = 2; // @11
                for (int k = j + 1; k < int(points.size()); ++k) { // @12
                    int x = points[k][0] - points[i][0]; // @13
                    int y = points[k][1] - points[i][1]; // @14
                    if (dx * y == dy * x) { // @15
                        count += 1; // @16
                    }
                }
                best = std::max(best, count); // @19
            }
        }
        return best; // @22
    }
};
%%
auto points = in.grid();
in.check(1 <= int(points.size()) && int(points.size()) <= 18, "矩阵行数超出范围。"s);
for (const auto& rowCheck : points) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 2, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(-10000 <= cell && cell <= 10000, "请检查矩阵中的值。"s);
    }
}
for (int iIn = 0; iIn < int(points.size()); ++iIn) {
    in.check(int(points[iIn].size()) == 2, "每个点需要两个坐标。"s);
    for (int jIn = 0; jIn < iIn; ++jIn) {
        in.check(points[jIn][0] != points[iIn][0] || points[jIn][1] != points[iIn][1], "坐标不能重复。"s);
    }
}
return s.maxPoints(points);
