class Solution {
public:
    string minWindow(const string& s, const string& pattern) { // @5
        int n = int(s.size()); // @6
        int m = int(pattern.size()); // @7
        int best = n + 1; // @8
        int start = 0; // @9
        int i = 0; // @10
        while (i < n) { // @11
            int j = 0; // @12
            while (i < n && j < m) { // @13
                if (s[i] == pattern[j]) { // @14
                    ++j; // @15
                }
                ++i; // @17
            }
            if (j < m) { // @19
                break; // @20
            }
            int end = i; // @22
            while (j > 0) { // @23
                --i; // @24
                if (s[i] == pattern[j - 1]) { // @25
                    --j; // @26
                }
            }
            int left = i; // @29
            if (end - left < best) { // @30
                start = left; // @31
                best = end - left; // @32
            }
            i = left + 1; // @34
        }
        if (best > n) { // @36
            return ""; // @37
        }
        return s.substr(start, best); // @39
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,64);
for(char ch:a) in.check(string("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ").find(ch)!=string::npos,"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,32);
for(char ch:b) in.check(string("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ").find(ch)!=string::npos,"请检查字符串字符。");
return s.minWindow(a, b);
