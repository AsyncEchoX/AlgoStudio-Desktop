class Solution {
public:
    int fourSumCount(vector<int>& a, vector<int>& b, vector<int>& c, vector<int>& d) { // @5
        vector<int> first = vector<int>(); // @6
        vector<int> second = vector<int>(); // @7
        for (int i = 0; i < int(a.size()); ++i) { // @8
            for (int j = 0; j < int(b.size()); ++j) { // @9
                first.push_back(a[i] + b[j]); // @10
                second.push_back(-(c[i] + d[j])); // @11
            }
        }
        sort(first.begin(), first.end()); // @14
        sort(second.begin(), second.end()); // @15
        int x = 0; // @16
        int y = 0; // @17
        int result = 0; // @18
        while (x < int(first.size()) && y < int(second.size())) { // @19
            if (first[x] < second[y]) { // @20
                x += 1; // @21
                continue; // @22
            }
            if (first[x] > second[y]) { // @24
                y += 1; // @25
                continue; // @26
            }
            int key = first[x]; // @28
            int startX = x; // @29
            int startY = y; // @30
            while (x < int(first.size()) && first[x] == key) { // @31
                x += 1; // @32
            }
            while (y < int(second.size()) && second[y] == key) { // @34
                y += 1; // @35
            }
            result += (x - startX) * (y - startY); // @37
        }
        return result; // @39
    }
};
%%
auto a = in.ints();
auto b = in.ints();
auto c = in.ints();
auto d = in.ints();
in.check(1 <= int(a.size()) && int(a.size()) <= 8, "a 长度应在 1 到 8 之间。"s);
for (int item : a) {
    in.check(-1000000000 <= item && item <= 1000000000, "a 每个值应在 -1000000000 至 1000000000 之间。"s);
}
in.check(1 <= int(b.size()) && int(b.size()) <= 8, "b 长度应在 1 到 8 之间。"s);
for (int item : b) {
    in.check(-1000000000 <= item && item <= 1000000000, "b 每个值应在 -1000000000 至 1000000000 之间。"s);
}
in.check(1 <= int(c.size()) && int(c.size()) <= 8, "c 长度应在 1 到 8 之间。"s);
for (int item : c) {
    in.check(-1000000000 <= item && item <= 1000000000, "c 每个值应在 -1000000000 至 1000000000 之间。"s);
}
in.check(1 <= int(d.size()) && int(d.size()) <= 8, "d 长度应在 1 到 8 之间。"s);
for (int item : d) {
    in.check(-1000000000 <= item && item <= 1000000000, "d 每个值应在 -1000000000 至 1000000000 之间。"s);
}
in.check(int(a.size()) == int(b.size()) && int(b.size()) == int(c.size()) && int(c.size()) == int(d.size()), "请给四个等长数组。"s);
return s.fourSumCount(a, b, c, d);
