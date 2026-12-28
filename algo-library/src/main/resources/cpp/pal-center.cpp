class Solution {
public:
    u16string longestPalindrome(const u16string& s) { // @5
        int start = 0, best = 0; // @6
        for (int c = 0; c < 2 * int(s.size()) - 1; c++) { // @7
            int lo = c / 2, hi = (c + 1) / 2; // @8
            while (lo >= 0 && hi < int(s.size()) && s[lo] == s[hi]) { // @9
                lo--; // @10
                hi++; // @11
            }
            if (hi - lo - 1 > best) { // @13
                start = lo + 1; // @14
                best = hi - lo - 1; // @15
            }
        }
        return s.substr(start, best); // @18
    }
};
%%
auto text = in.text();
in.check(text.size() <= 18, "字符串最多 18 个字符");
for (char16_t ch : text) in.check(ch < 0xD800 || ch > 0xDFFF, "请使用单 UTF-16 单元字符");
return s.longestPalindrome(text);
