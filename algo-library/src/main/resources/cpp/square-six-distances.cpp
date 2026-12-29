class Solution {
public:
    bool validSquare(vector<vector<int>>& points) { // @5
        vector<long long> dist = vector<long long>(); // @6
        for (int i = 0; i < 4; ++i) { // @7
            for (int j = i + 1; j < 4; ++j) { // @8
                long long dx = static_cast<long long>(points[i][0]) - points[j][0]; // @9
                long long dy = static_cast<long long>(points[i][1]) - points[j][1]; // @10
                dist.push_back(dx * dx + dy * dy); // @11
            }
        }
        sort(dist.begin(), dist.end()); // @14
        long long side = dist[0]; // @15
        return side > 0 && dist[3] == side && dist[4] == 2 * side && dist[5] == 2 * side; // @16
    }
};
%%
auto points = in.grid();
in.check(1 <= int(points.size()) && int(points.size()) <= 4, "矩阵行数超出范围。"s);
for (const auto& rowCheck : points) {
    in.check(1 <= int(rowCheck.size()) && int(rowCheck.size()) <= 2, "矩阵列数超出范围。"s);
    for (int cell : rowCheck) {
        in.check(-100000000 <= cell && cell <= 100000000, "请检查矩阵中的值。"s);
    }
}
in.check(int(points.size()) == 4 && int(points[0].size()) == 2, "请输入四行两列坐标。"s);
return s.validSquare(points);
