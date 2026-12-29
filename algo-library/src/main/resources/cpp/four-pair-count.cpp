class Solution {
public:
    int fourSumCount(vector<int>& a, vector<int>& b, vector<int>& c, vector<int>& d) { // @5
        unordered_map<int, int> freq = unordered_map<int, int>(); // @6
        for (int x : a) { // @7
            for (int y : b) { // @8
                int key = x + y; // @9
                freq[key] = (freq.contains(key) ? freq.at(key) : 0) + 1; // @10
            }
        }
        int result = 0; // @13
        for (int u : c) { // @14
            for (int v : d) { // @15
                int need = -(u + v); // @16
                result += (freq.contains(need) ? freq.at(need) : 0); // @17
            }
        }
        return result; // @20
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
