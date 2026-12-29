class Solution {
public:
    vector<int> intersect(vector<int>& a, vector<int>& b) { // @5
        vector<int> first = a; // @6
        vector<int> second = b; // @7
        sort(first.begin(), first.end()); // @8
        sort(second.begin(), second.end()); // @9
        unordered_map<int, int> matches = unordered_map<int, int>(); // @10
        int i = 0; // @11
        int j = 0; // @12
        while (i < int(first.size()) && j < int(second.size())) { // @13
            if (first[i] < second[j]) { // @14
                i += 1; // @15
                continue; // @16
            }
            if (first[i] > second[j]) { // @18
                j += 1; // @19
                continue; // @20
            }
            int key = first[i]; // @22
            matches[key] = (matches.contains(key) ? matches.at(key) : 0) + 1; // @23
            i += 1; // @24
            j += 1; // @25
        }
        vector<int> result = vector<int>(); // @27
        for (int value : b) { // @28
            if ((matches.contains(value) ? matches.at(value) : 0) > 0) { // @29
                result.push_back(value); // @30
                matches[value] -= 1; // @31
            }
        }
        return result; // @34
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
