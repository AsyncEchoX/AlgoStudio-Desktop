class Solution {
public:
    long long computeArea(vector<int>& a, vector<int>& b) { // @5
        vector<int> edges = vector<int>{a[0], a[2], b[0], b[2]}; // @6
        sort(edges.begin(), edges.end()); // @7
        long long total = 0LL; // @8
        for (int i = 1; i < 4; ++i) { // @9
            int left = edges[i - 1]; // @10
            int right = edges[i]; // @11
            if (left == right) { // @12
                continue; // @13
            }
            bool first = a[0] <= left && right <= a[2]; // @15
            bool second = b[0] <= left && right <= b[2]; // @16
            long long height = 0LL; // @17
            if (first) { // @18
                height += a[3] - a[1]; // @19
            }
            if (second) { // @21
                height += b[3] - b[1]; // @22
            }
            if (first && second) { // @24
                height -= std::max(0, std::min(a[3], b[3]) - std::max(a[1], b[1])); // @25
            }
            total += height * (right - left); // @27
        }
        return total; // @29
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
