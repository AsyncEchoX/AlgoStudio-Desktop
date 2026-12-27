class Solution {
public:
    void add(unordered_map<char16_t, int>& diff, char16_t c, int delta) { // @5 引用修改频次差，零频字符不占表项
        int value = diff[c] + delta; // @6 不存在的键自动得到初值 0
        if (value == 0) diff.erase(c); // @7
        else diff[c] = value; // @8
    }

    vector<int> findAnagrams(const u16string& s, const u16string& p) { // @11 按 UTF-16 单元统计，两行索引都从 0 开始
        vector<int> ans; // @12
        unordered_map<char16_t, int> diff; // @13
        int m = int(p.size()); // @14
        for (int i = 0; i < m; ++i) { // @15
            add(diff, p[i], -1); // @16
        }
        for (int right = 0; right < int(s.size()); ++right) { // @18
            add(diff, s[right], 1); // @19
            if (right >= m) { // @20
                add(diff, s[right - m], -1); // @21
            }
            if (right + 1 >= m && diff.empty()) { // @23
                ans.push_back(right - m + 1); // @24
            }
        }
        return ans; // @27
    }
};
%%
auto text = in.text();
auto p = in.text();
in.check(text.size() <= 128 && p.size() <= 128 && !p.empty(), "主串最多 128 个字符，模式长度须为 1 至 128");
return s.findAnagrams(text, p);
