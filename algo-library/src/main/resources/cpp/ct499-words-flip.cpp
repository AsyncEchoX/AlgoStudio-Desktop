class Solution {
public:
    u16string reverseWords(const u16string& s) { // @5
        u16string a = s; // @6
        int i = 0, w = 0; // @7
        flip(a, 0, int(a.size()) - 1); // @8
        while (i < int(a.size())) { // @9
            if (a[i] == ' ') { // @10
                i++; // @11
                continue; // @12
            }
            int l = i; // @14
            while (i < int(a.size()) && a[i] != ' ') { // @15
                i++; // @16
            }
            flip(a, l, i - 1); // @18
            if (w > 0) { // @19
                a[w++] = ' '; // @20
            }
            while (l < i) { // @22
                a[w++] = a[l++]; // @23
            }
        }
        return a.substr(0, w); // @26
    }
    void flip(u16string& a, int l, int r) { // @28
        while (l < r) { // @29
            char16_t tmp = a[l]; // @30
            a[l] = a[r]; // @31
            a[r] = tmp; // @32
            l++; // @33
            r--; // @34
        }
    }
};
%%
auto x=in.text();
in.check(x.size()<=128,"句子最多 128 个编码单元");
return s.reverseWords(x);
