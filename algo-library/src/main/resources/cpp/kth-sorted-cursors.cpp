class Solution {
public:
    int kthSmallest(vector<int>& a, vector<int>& b, int k) { // @5
        int i = 0; // @6
        int j = 0; // @7
        int result = 0; // @8
        for (int count = 0; count < k; ++count) { // @9
            if (j == int(b.size()) || i < int(a.size()) && a[i] <= b[j]) { // @10
                result = a[i]; // @11
                i += 1; // @12
            } else { // @13
                result = b[j]; // @14
                j += 1; // @15
            }
        }
        return result; // @18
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
