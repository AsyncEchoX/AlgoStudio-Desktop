class Solution {
public:
    bool isValid(const string& s) { // @5
        int n = int(s.size()); // @6
        string text = s; // @7
        while (int(text.size()) > 0) { // @8
            int i = text.find("abc") == string::npos ? -1 : int(text.find("abc")); // @9
            if (i < 0) { // @10
                return false; // @11
            }
            text = text.substr(0, i) + text.substr(i + 3); // @13
        }
        return true; // @15
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,120);
for(char ch:a) in.check(string("abc").find(ch)!=string::npos,"请检查字符串字符。");
return s.isValid(a);
