class Solution {
public:
    bool isIsomorphic(const u16string& first, const u16string& second) { // @5
        if (int(first.size()) != int(second.size())) { // @6
            return false; // @7
        }
        unordered_map<char16_t, char16_t> forward = unordered_map<char16_t, char16_t>(); // @9
        unordered_map<char16_t, char16_t> backward = unordered_map<char16_t, char16_t>(); // @10
        for (int i = 0; i < int(first.size()); ++i) { // @11
            char16_t a = first[i]; // @12
            char16_t bch = second[i]; // @13
            if (forward.contains(a) && forward[a] != bch) { // @14
                return false; // @15
            }
            if (backward.contains(bch) && backward[bch] != a) { // @17
                return false; // @18
            }
            forward[a] = bch; // @20
            backward[bch] = a; // @21
        }
        return true; // @23
    }
};
%%
auto first = in.text();
auto second = in.text();
in.check(0 <= int(first.size()) && int(first.size()) <= 56, "first 长度应在 0 到 56 之间。"s);
in.check(0 <= int(second.size()) && int(second.size()) <= 56, "second 长度应在 0 到 56 之间。"s);
return s.isIsomorphic(first, second);
