class Solution {
public:
    string gcdOfStrings(const string& str1, const string& str2) { // @5
        int m = int(str1.size()); // @6
        int n = int(str2.size()); // @7
        int limit = min(m, n); // @8
        for (int d = limit; d > 0; --d) { // @9
            if (m % d == 0 && n % d == 0) { // @10
                int i = d; // @11
                while (i < m && str1[i] == str1[i % d]) { // @12
                    ++i; // @13
                }
                int j = 0; // @15
                while (j < n && str2[j] == str1[j % d]) { // @16
                    ++j; // @17
                }
                if (i == m && j == n) { // @19
                    return str1.substr(0, d); // @20
                }
            }
        }
        return ""; // @24
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,64);
for(char ch:a) in.check(string("ABCDEFGHIJKLMNOPQRSTUVWXYZ").find(ch)!=string::npos,"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,64);
for(char ch:b) in.check(string("ABCDEFGHIJKLMNOPQRSTUVWXYZ").find(ch)!=string::npos,"请检查字符串字符。");
return s.gcdOfStrings(a, b);
