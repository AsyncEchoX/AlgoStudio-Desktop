class Solution {
public:
    int countBinarySubstrings(const string& s) { // @5
        int n = int(s.size()); // @6
        int total = 0; // @7
        for (int i = 1; i < n; ++i) { // @8
            if (s[i - 1] != s[i]) { // @9
                int left = i - 1; // @10
                int right = i; // @11
                while (left >= 0 && right < n && s[left] == s[i - 1] && s[right] == s[i]) { // @12
                    ++total; // @13
                    --left; // @14
                    ++right; // @15
                }
            }
        }
        return total; // @19
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,64);
for(char ch:a) in.check(string("01").find(ch)!=string::npos,"请检查字符串字符。");
return s.countBinarySubstrings(a);
