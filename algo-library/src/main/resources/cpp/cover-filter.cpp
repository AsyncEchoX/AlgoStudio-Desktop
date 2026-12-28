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
        vector<int> idx; // @15
        for (int i = 0; i < int(s.size()); i++) { // @16
            if (need.contains(s[i])) { // @17
                idx.push_back(i); // @18
            }
        }
        int l = 0, missing = int(p.size()); // @21
        for (int r = 0; r < int(idx.size()); r++) { // @22
            int right = idx[r]; // @23
            char16_t c = s[right]; // @24
            int count = need[c]; // @25
            if (count > 0) { // @26
                missing--; // @27
            }
            need[c] = count - 1; // @29
            while (missing == 0) { // @30
                int left = idx[l++]; // @31
                if (right - left + 1 < best) { // @32
                    start = left; // @33
                    best = right - left + 1; // @34
                }
                char16_t out = s[left]; // @36
                ++need[out]; // @37
                if (need[out] > 0) { // @38
                    missing++; // @39
                }

            }
        }
        return best > int(s.size()) ? u"" : s.substr(start, best); // @44
    }
};
%%
auto text = in.text();
auto p = in.text();
in.check(text.size() <= 128 && p.size() <= 128, "每串最多 128 个字符");
return s.minWindow(text, p);
