class Solution {
public:
    int kthSmallest(vector<int>& a, vector<int>& b, int k) { // @5
        int i = 0; // @6
        int j = 0; // @7
        while (i < int(a.size()) && j < int(b.size())) { // @8
            if (k == 1) { // @9
                return std::min(a[i], b[j]); // @10
            }
            int x = std::min(int(a.size()) - i, k / 2); // @12
            int y = std::min(int(b.size()) - j, k / 2); // @13
            if (a[i + x - 1] <= b[j + y - 1]) { // @14
                i += x; // @15
                k -= x; // @16
            } else { // @17
                j += y; // @18
                k -= y; // @19
            }
        }
        if (i == int(a.size())) { // @22
            return b[j + k - 1]; // @23
        }
        return a[i + k - 1]; // @25
    }
};
%%
auto a = in.ints();
auto b = in.ints();
auto k = in.num();
in.check(0 <= int(a.size()) && int(a.size()) <= 48, "a 长度应在 0 到 48 之间。"s);
for (int item : a) {
    in.check(-2147483648LL <= item && item <= 2147483647, "a 每个值应在 -2147483648 至 2147483647 之间。"s);
}
for (int z = 1; z < int(a.size()); ++z) {
    in.check(a[z - 1] <= a[z], "输入需要非递减。"s);
}
in.check(0 <= int(b.size()) && int(b.size()) <= 48, "b 长度应在 0 到 48 之间。"s);
for (int item : b) {
    in.check(-2147483648LL <= item && item <= 2147483647, "b 每个值应在 -2147483648 至 2147483647 之间。"s);
}
for (int z = 1; z < int(b.size()); ++z) {
    in.check(b[z - 1] <= b[z], "输入需要非递减。"s);
}
in.check(1 <= k && k <= int(a.size()) + int(b.size()), "k 需要在 1 至总元素数之间。"s);
return s.kthSmallest(a, b, k);
