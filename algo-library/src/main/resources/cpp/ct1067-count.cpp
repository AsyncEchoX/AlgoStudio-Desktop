class Solution {
public:
    char findTheDifference(string s, string t) { // @5
        int n = int(s.size()); // @6
        vector<int> count(26); // @7
        for (int i = 0; i < n; ++i) { // @8
            int x = s[i] - 'a'; // @9
            count[x] += 1; // @10
        }
        for (int j = 0; j < n + 1; ++j) { // @12
            int x = t[j] - 'a'; // @13
            if (count[x] == 0) { // @14
                return t[j]; // @15
            }
            count[x] -= 1; // @17
        }
        return '-'; // @19
    }
};
%%
auto a=in.line(),b=in.line();
in.check(regex_match(a,regex("[a-z]{0,63}"))&&regex_match(b,regex("[a-z]+"))&&b.size()==a.size()+1,"小写串长度无效。");
int counts[26]={};for(char c:b)counts[c-'a']++;for(char c:a)in.check(--counts[c-'a']>=0,"缺少原有字母。");
return s.findTheDifference(a,b);
