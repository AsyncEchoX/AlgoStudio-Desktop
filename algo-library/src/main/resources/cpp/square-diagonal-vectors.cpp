class Solution {
public:
    bool validSquare(vector<vector<int>>& points) { // @5
        for (int i = 1; i < 4; ++i) { // @6
            int j = i % 3 + 1; // @7
            int k = j % 3 + 1; // @8
            if (points[0][0] + points[i][0] != points[j][0] + points[k][0]) { // @9
                continue; // @10
            }
            if (points[0][1] + points[i][1] != points[j][1] + points[k][1]) { // @12
                continue; // @13
            }
            long long ax = static_cast<long long>(points[i][0]) - points[0][0]; // @15
            long long ay = static_cast<long long>(points[i][1]) - points[0][1]; // @16
            long long bx = static_cast<long long>(points[k][0]) - points[j][0]; // @17
            long long by = static_cast<long long>(points[k][1]) - points[j][1]; // @18
            long long length = ax * ax + ay * ay; // @19
            if (length > 0 && length == bx * bx + by * by && ax * bx + ay * by == 0) { // @20
                return true; // @21
            }
        }
        return false; // @24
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
