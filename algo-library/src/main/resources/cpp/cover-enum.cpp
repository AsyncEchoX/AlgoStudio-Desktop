class Solution {
public:
    u16string minWindow(const u16string& s, const u16string& p) { // @5
        unordered_map<char16_t,int> need; // @6
        if (p.empty()) { // @7
            return u""; // @8
        }
        for (int i = 0; i < int(p.size()); i++) { // @10
            char16_t c = p[i]; // @11
            ++need[c]; // @12
        }
        int start = 0, best = int(s.size()) + 1; // @14
        for (int left = 0; left + int(p.size()) <= int(s.size()); left++) { // @15
            auto rest = need; // @16
            int missing = int(p.size()); // @17
            for (int right = left; right < int(s.size()) && right - left + 1 < best; right++) { // @18
                char16_t c = s[right]; // @19
                if (rest.contains(c) && rest[c] > 0) { // @20
                    --rest[c]; // @21
                    missing--; // @22
                }
                if (missing == 0) { // @24
                    start = left; // @25
                    best = right - left + 1; // @26
                    break; // @27
                }
            }
        }
        return best > int(s.size()) ? u"" : s.substr(start, best); // @31
    }
};
%%
auto text = in.text();
auto p = in.text();
in.check(text.size() <= 128 && p.size() <= 128, "每串最多 128 个字符");
return s.minWindow(text, p);
