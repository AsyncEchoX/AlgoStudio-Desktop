class Solution {
public:
    template<class Char> // 可处理普通 string 和按 UTF-16 编码单元存储的 u16string
    int strStr(const basic_string<Char>& text, const basic_string<Char>& pattern) { // @5
        int m = int(pattern.size()); // @6
        if (m == 0) { // @7
            return 0; // @8
        }
        vector<int> pi(m); // @10
        for (int i = 1, j = 0; i < m; ++i) { // @11
            while (j > 0 && pattern[i] != pattern[j]) { // @12
                j = pi[j - 1]; // @13
            }
            if (pattern[i] == pattern[j]) ++j; // @15
            pi[i] = j; // @16
        }
        for (int i = 0, j = 0; i < int(text.size()); ++i) { // @18
            while (j > 0 && text[i] != pattern[j]) { // @19
                j = pi[j - 1]; // @20
            }
            if (text[i] == pattern[j]) ++j; // @22
            if (j == m) { // @23
                return i - j + 1; // @24
            }
        }
        return -1; // @27
    }
};
%%
auto text = in.text();
auto pattern = in.text();
in.check(text.size() <= 128 && pattern.size() <= 64, "超出文本或模式串长度上限");
return s.strStr(text, pattern);
