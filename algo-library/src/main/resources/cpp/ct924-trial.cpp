class Solution {
public:
    string lastSubstring(const string& s) { // @5
        int n = int(s.size()); // @6
        int i = 0; // @7
        for (int j = 1; j < n; ++j) { // @8
            int k = 0; // @9
            while (j + k < n && s[i + k] == s[j + k]) { // @10
                ++k; // @11
            }
            bool better = j + k < n && s[i + k] < s[j + k]; // @13
            if (better) { // @14
                i = j; // @15
            }
        }
        return s.substr(i); // @18
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,64);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
return s.lastSubstring(a);
