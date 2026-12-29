class Solution {
public:
    string lastSubstring(const string& s) { // @5
        int n = int(s.size()); // @6
        int i = 0; // @7
        int j = 1; // @8
        int k = 0; // @9
        while (j + k < n) { // @10
            char a = s[i + k]; // @11
            char b = s[j + k]; // @12
            if (a == b) { // @13
                ++k; // @14
            } else { // @15
                if (a < b) { // @16
                    i = max(i + k + 1, j); // @17
                    j = i + 1; // @18
                } else { // @19
                    j += k + 1; // @20
                }
                k = 0; // @22
            }
        }
        return s.substr(i); // @25
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,64);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
return s.lastSubstring(a);
