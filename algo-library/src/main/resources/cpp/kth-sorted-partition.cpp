class Solution {
public:
    int kthSmallest(vector<int>& a, vector<int>& b, int k) { // @5
        int low = std::max(0, k - int(b.size())); // @6
        int high = std::min(k, int(a.size())); // @7
        while (low < high) { // @8
            int i = (low + high) / 2; // @9
            int j = k - i; // @10
            if (a[i] < b[j - 1]) { // @11
                low = i + 1; // @12
            } else { // @13
                high = i; // @14
            }
        }
        int i = low; // @17
        int j = k - i; // @18
        if (i == 0) { // @19
            return b[j - 1]; // @20
        }
        if (j == 0) { // @22
            return a[i - 1]; // @23
        }
        return std::max(a[i - 1], b[j - 1]); // @25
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
