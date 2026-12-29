class Solution {
public:
    int countBinarySubstrings(const string& s) { // @5
        int n = int(s.size()); // @6
        int total = 0; // @7
        int prev = 0; // @8
        int cur = 1; // @9
        for (int i = 1; i < n; ++i) { // @10
            if (s[i] == s[i - 1]) { // @11
                ++cur; // @12
            } else { // @13
                prev = cur; // @14
                cur = 1; // @15
            }
            if (cur <= prev) { // @17
                ++total; // @18
            }
        }
        return total; // @21
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,64);
for(char ch:a) in.check(string("01").find(ch)!=string::npos,"请检查字符串字符。");
return s.countBinarySubstrings(a);
