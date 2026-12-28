class Solution {
public:
    u16string longestPalindrome(const u16string& s) { // @5
        int n = 2 * int(s.size()) + 1; // @6
        vector<int> a(n); // @7
        vector<int> p(n); // @8
        for (int i = 0; i < n; i++) { // @9
            a[i] = i % 2 == 0 ? -1 : s[i/2]; // @10
        }
        int center = 0, right = 0, start = 0, best = 0; // @12
        for (int i = 0; i < n; i++) { // @13
            if (i < right) { // @14
                int mirror = 2 * center - i; // @15
                p[i] = min(p[mirror], right - i); // @16
            }
            while (i - p[i] > 0 && i + p[i] + 1 < n && a[i-p[i]-1] == a[i+p[i]+1]) { // @18
                p[i]++; // @19
            }
            if (i + p[i] > right) { // @21
                center = i; // @22
                right = i + p[i]; // @23
            }
            if (p[i] > best) { // @25
                start = (i - p[i]) / 2; // @26
                best = p[i]; // @27
            }
        }
        return s.substr(start, best); // @30
    }
};
%%
auto text = in.text();
in.check(text.size() <= 18, "字符串最多 18 个字符");
for (char16_t ch : text) in.check(ch < 0xD800 || ch > 0xDFFF, "请使用单 UTF-16 单元字符");
return s.longestPalindrome(text);
