class Solution {
public:
    int maxPoints(vector<vector<int>>& points) { // @5
        int best = 1; // @6
        for (int i = 0; i < int(points.size()); ++i) { // @7
            unordered_map<string, int> counts = unordered_map<string, int>(); // @8
            for (int j = i + 1; j < int(points.size()); ++j) { // @9
                int dx = points[j][0] - points[i][0]; // @10
                int dy = points[j][1] - points[i][1]; // @11
                int a = std::abs(dx); // @12
                int b = std::abs(dy); // @13
                while (b != 0) { // @14
                    int rest = a % b; // @15
                    a = b; // @16
                    b = rest; // @17
                }
                if (dx < 0 || dx == 0 && dy < 0) { // @19
                    a = -a; // @20
                }
                dx = dx / a; // @22
                dy = dy / a; // @23
                string key = to_string(dx) + "/"s + to_string(dy); // @24
                counts[key] = (counts.contains(key) ? counts.at(key) : 0) + 1; // @25
                best = std::max(best, counts[key] + 1); // @26
            }
        }
        return best; // @29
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
