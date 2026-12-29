class Solution {
public:
    vector<int> intersection(vector<int>& a, vector<int>& b) { // @5
        sort(a.begin(), a.end()); // @6
        sort(b.begin(), b.end()); // @7
        int i = 0; // @8
        int j = 0; // @9
        vector<int> ans = vector<int>(); // @10
        while (i < int(a.size()) && j < int(b.size())) { // @11
            if (a[i] < b[j]) { // @12
                i += 1; // @13
                continue; // @14
            }
            if (a[i] > b[j]) { // @16
                j += 1; // @17
                continue; // @18
            }
            if (int(ans.size()) == 0 || ans.back() != a[i]) { // @20
                ans.push_back(a[i]); // @21
            }
            i += 1; // @23
            j += 1; // @24
        }
        return ans; // @26
    }
};
%%
auto a = in.ints();
auto b = in.ints();
in.check(0 <= int(a.size()) && int(a.size()) <= 64, "a 长度应在 0 到 64 之间。"s);
for (int item : a) {
    in.check(-1000000 <= item && item <= 1000000, "a 每个值应在 -1000000 至 1000000 之间。"s);
}
in.check(0 <= int(b.size()) && int(b.size()) <= 64, "b 长度应在 0 到 64 之间。"s);
for (int item : b) {
    in.check(-1000000 <= item && item <= 1000000, "b 每个值应在 -1000000 至 1000000 之间。"s);
}
return s.intersection(a, b);
