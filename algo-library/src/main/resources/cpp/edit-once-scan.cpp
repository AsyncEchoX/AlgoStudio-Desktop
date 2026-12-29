class Solution {
public:
    bool oneEditAway(const u16string& first, const u16string& second) { // @5
        int m = int(first.size()); // @6
        int n = int(second.size()); // @7
        if (std::abs(m - n) > 1) { // @8
            return false; // @9
        }
        int i = 0; // @11
        int j = 0; // @12
        bool changed = false; // @13
        while (i < m && j < n) { // @14
            if (first[i] == second[j]) { // @15
                i += 1; // @16
                j += 1; // @17
            } else { // @18
                if (changed) { // @19
                    return false; // @20
                }
                changed = true; // @22
                if (m >= n) { // @23
                    i += 1; // @24
                }
                if (n >= m) { // @26
                    j += 1; // @27
                }
            }
        }
        return true; // @31
    }
};
%%
auto first = in.text();
auto second = in.text();
in.check(0 <= int(first.size()) && int(first.size()) <= 64, "first 长度应在 0 到 64 之间。"s);
in.check(0 <= int(second.size()) && int(second.size()) <= 64, "second 长度应在 0 到 64 之间。"s);
return s.oneEditAway(first, second);
