class Solution {
public:
    vector<int> advantageCount(vector<int>& a, vector<int>& b) { // @5
        int n = int(a.size()); // @6
        sort(a.begin(), a.end()); // @7
        vector<vector<int>> opponents = vector<vector<int>>(n, vector<int>(2)); // @8
        for (int i = 0; i < n; ++i) { // @9
            opponents[i][0] = b[i]; // @10
            opponents[i][1] = i; // @11
        }
        stable_sort(opponents.begin(), opponents.end(), [](const auto& x, const auto& y) { return x[0] > y[0]; }); // @13
        int left = 0; // @14
        int right = n - 1; // @15
        vector<int> result = vector<int>(n); // @16
        for (const auto& pair : opponents) { // @17
            int pos = pair[1]; // @18
            if (a[right] > pair[0]) { // @19
                result[pos] = a[right]; // @20
                right -= 1; // @21
            } else { // @22
                result[pos] = a[left]; // @23
                left += 1; // @24
            }
        }
        return result; // @27
    }
};
%%
auto a = in.ints();
auto b = in.ints();
in.check(1 <= int(a.size()) && int(a.size()) <= 28, "a 长度应在 1 到 28 之间。"s);
for (int item : a) {
    in.check(0 <= item && item <= 1000000000, "a 每个值应在 0 至 1000000000 之间。"s);
}
in.check(1 <= int(b.size()) && int(b.size()) <= 28, "b 长度应在 1 到 28 之间。"s);
for (int item : b) {
    in.check(0 <= item && item <= 1000000000, "b 每个值应在 0 至 1000000000 之间。"s);
}
in.check(int(a.size()) == int(b.size()), "两列长度应当相等。"s);
return s.advantageCount(a, b);
