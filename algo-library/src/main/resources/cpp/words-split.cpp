class Solution {
public:
    u16string reverseWords(const u16string& s) { // @5
        vector<u16string> words; // @6
        int start = 0; // @7
        for (int i = 0; i <= int(s.size()); i++) { // @8
            if (i == int(s.size()) || s[i] == ' ') { // @9
                if (start < i) { // @10
                    words.push_back(s.substr(start, i - start)); // @11
                }
                start = i + 1; // @13
            }
        }
        u16string ans; // @16
        for (int i = int(words.size()) - 1; i >= 0; i--) { // @17
            if (int(ans.size()) > 0) { // @18
                ans.push_back(' '); // @19
            }
            ans += words[i]; // @21
        }
        return ans; // @23
    }
};
%%
auto x=in.text();
in.check(x.size()<=128,"句子最多 128 个编码单元");
return s.reverseWords(x);
