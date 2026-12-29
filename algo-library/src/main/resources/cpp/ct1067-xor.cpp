class Solution {
public:
    char findTheDifference(string s, string t) { // @5
        int n = int(s.size()); // @6
        int value = 0; // @7
        for (int i = 0; i < n; ++i) { // @8
            value ^= s[i]; // @9
        }
        for (int j = 0; j < n + 1; ++j) { // @11
            value ^= t[j]; // @12
        }
        return char(value); // @14
    }
};
%%
auto a=in.line(),b=in.line();
in.check(regex_match(a,regex("[a-z]{0,63}"))&&regex_match(b,regex("[a-z]+"))&&b.size()==a.size()+1,"小写串长度无效。");
int counts[26]={};for(char c:b)counts[c-'a']++;for(char c:a)in.check(--counts[c-'a']>=0,"缺少原有字母。");
return s.findTheDifference(a,b);
