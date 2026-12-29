class Solution {
public:
    string gcdOfStrings(const string& str1, const string& str2) { // @5
        int m = int(str1.size()); // @6
        int n = int(str2.size()); // @7
        bool valid = str1 + str2 == str2 + str1; // @8
        if (!valid) { // @9
            return ""; // @10
        }
        while (n > 0) { // @12
            int r = m % n; // @13
            m = n; // @14
            n = r; // @15
        }
        return str1.substr(0, m); // @17
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,64);
for(char ch:a) in.check(string("ABCDEFGHIJKLMNOPQRSTUVWXYZ").find(ch)!=string::npos,"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,64);
for(char ch:b) in.check(string("ABCDEFGHIJKLMNOPQRSTUVWXYZ").find(ch)!=string::npos,"请检查字符串字符。");
return s.gcdOfStrings(a, b);
