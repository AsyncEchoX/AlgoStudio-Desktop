class Solution {
public:
    vector<int> intersect(vector<int>& a, vector<int>& b) { // @5
        unordered_map<int, int> left = unordered_map<int, int>(); // @6
        for (int x : a) { // @7
            left[x] = (left.contains(x) ? left.at(x) : 0) + 1; // @8
        }
        vector<int> result = vector<int>(); // @10
        for (int y : b) { // @11
            if ((left.contains(y) ? left.at(y) : 0) > 0) { // @12
                result.push_back(y); // @13
                left[y] -= 1; // @14
            }
        }
        return result; // @17
    }
};
%%
auto a = in.ints();
auto b = in.ints();
in.check(0 <= int(a.size()) && int(a.size()) <= 40, "a 长度应在 0 到 40 之间。"s);
for (int item : a) {
    in.check(-2147483648LL <= item && item <= 2147483647, "a 每个值应在 -2147483648 至 2147483647 之间。"s);
}
in.check(0 <= int(b.size()) && int(b.size()) <= 40, "b 长度应在 0 到 40 之间。"s);
for (int item : b) {
    in.check(-2147483648LL <= item && item <= 2147483647, "b 每个值应在 -2147483648 至 2147483647 之间。"s);
}
return s.intersect(a, b);
