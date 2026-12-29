class Solution {
public:
    long long smallestDifference(vector<int>& a, vector<int>& b) { // @5
        sort(a.begin(), a.end()); // @6
        sort(b.begin(), b.end()); // @7
        int i = 0; // @8
        int j = 0; // @9
        long long best = 4294967296LL; // @10
        while (i < int(a.size()) && j < int(b.size())) { // @11
            long long diff = static_cast<long long>(a[i]) - b[j]; // @12
            best = std::min(best, std::abs(diff)); // @13
            if (diff == 0) { // @14
                return 0LL; // @15
            }
            if (diff < 0) { // @17
                i += 1; // @18
            } else { // @19
                j += 1; // @20
            }
        }
        return best; // @23
    }
};
%%
auto a = in.ints();
auto b = in.ints();
in.check(1 <= int(a.size()) && int(a.size()) <= 48, "a 长度应在 1 到 48 之间。"s);
for (int item : a) {
    in.check(-2147483648LL <= item && item <= 2147483647, "a 每个值应在 -2147483648 至 2147483647 之间。"s);
}
in.check(1 <= int(b.size()) && int(b.size()) <= 48, "b 长度应在 1 到 48 之间。"s);
for (int item : b) {
    in.check(-2147483648LL <= item && item <= 2147483647, "b 每个值应在 -2147483648 至 2147483647 之间。"s);
}
return s.smallestDifference(a, b);
