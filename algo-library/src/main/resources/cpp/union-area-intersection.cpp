class Solution {
public:
    long long computeArea(vector<int>& a, vector<int>& b) { // @5
        long long first = static_cast<long long>(a[2] - a[0]) * (a[3] - a[1]); // @6
        long long second = static_cast<long long>(b[2] - b[0]) * (b[3] - b[1]); // @7
        int width = std::max(0, std::min(a[2], b[2]) - std::max(a[0], b[0])); // @8
        int height = std::max(0, std::min(a[3], b[3]) - std::max(a[1], b[1])); // @9
        return first + second - static_cast<long long>(width) * height; // @10
    }
};
%%
auto a = in.ints();
auto b = in.ints();
in.check(4 <= int(a.size()) && int(a.size()) <= 4, "a 长度应在 4 到 4 之间。"s);
for (int item : a) {
    in.check(-1000000000 <= item && item <= 1000000000, "a 每个值应在 -1000000000 至 1000000000 之间。"s);
}
in.check(a[0] < a[2] && a[1] < a[3], "请先给左下角，再给右上角。"s);
in.check(4 <= int(b.size()) && int(b.size()) <= 4, "b 长度应在 4 到 4 之间。"s);
for (int item : b) {
    in.check(-1000000000 <= item && item <= 1000000000, "b 每个值应在 -1000000000 至 1000000000 之间。"s);
}
in.check(b[0] < b[2] && b[1] < b[3], "请先给左下角，再给右上角。"s);
return s.computeArea(a, b);
