class Solution {
public:
    bool isIsomorphic(const u16string& first, const u16string& second) { // @5
        if (int(first.size()) != int(second.size())) { // @6
            return false; // @7
        }
        unordered_map<char16_t, int> lastA = unordered_map<char16_t, int>(); // @9
        unordered_map<char16_t, int> lastB = unordered_map<char16_t, int>(); // @10
        for (int i = 0; i < int(first.size()); ++i) { // @11
            char16_t a = first[i]; // @12
            char16_t bch = second[i]; // @13
            int prevA = (lastA.contains(a) ? lastA.at(a) : -1); // @14
            int prevB = (lastB.contains(bch) ? lastB.at(bch) : -1); // @15
            if (prevA != prevB) { // @16
                return false; // @17
            }
            lastA[a] = i; // @19
            lastB[bch] = i; // @20
        }
        return true; // @22
    }
};
%%
auto first = in.text();
auto second = in.text();
in.check(0 <= int(first.size()) && int(first.size()) <= 56, "first 长度应在 0 到 56 之间。"s);
in.check(0 <= int(second.size()) && int(second.size()) <= 56, "second 长度应在 0 到 56 之间。"s);
return s.isIsomorphic(first, second);
