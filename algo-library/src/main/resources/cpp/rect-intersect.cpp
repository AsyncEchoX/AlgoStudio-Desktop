class Solution {
public:
    bool isRectangleOverlap(vector<int>& a, vector<int>& b) { // @5
        int left = std::max(a[0], b[0]); // @6
        int right = std::min(a[2], b[2]); // @7
        int bottom = std::max(a[1], b[1]); // @8
        int top = std::min(a[3], b[3]); // @9
        return left < right && bottom < top; // @10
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
return s.isRectangleOverlap(a, b);
