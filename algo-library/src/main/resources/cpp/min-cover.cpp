class Solution {
public:
    u16string minWindow(const u16string& s, const u16string& p) { // @5
        unordered_map<char16_t, int> need; // @6 按 UTF-16 单元统计还缺少的字符数量
        if (p.empty()) { // @7
            return u""; // @8
        }
        for (char16_t c : p) { // @10
            ++need[c]; // @11
        }
        int missing = int(p.size()), left = 0; // @13
        int start = 0, best = int(s.size()) + 1; // @14
        for (int right = 0; right < int(s.size()); ++right) { // @15
            char16_t c = s[right]; // @16
            if (need.contains(c)) { // @17
                int count = need[c]; // @18
                if (count > 0) --missing; // @19
                need[c] = count - 1; // @20
            }
            while (missing == 0) { // @22
                if (right - left + 1 < best) { // @23
                    start = left; // @24
                    best = right - left + 1; // @25
                }
                char16_t d = s[left++]; // @27
                if (need.contains(d)) { // @28
                    int count = need[d] + 1; // @29
                    need[d] = count; // @30
                    if (count > 0) ++missing; // @31
                }
            }
        }
        return best > int(s.size()) ? u"" : s.substr(start, best); // @35 无解返回空串，有解则按起点和长度截取
    }
};
%%
auto text = in.text();
auto p = in.text();
in.check(text.size() <= 128 && p.size() <= 128, "每串最多 128 个字符");
return s.minWindow(text, p);
