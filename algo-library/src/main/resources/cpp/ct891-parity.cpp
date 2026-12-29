class Solution {
public:
    string reformat(const string& s) { // @5
        int n = s.size(); // @6
        int letters = 0; // @7
        for (char c:s) { // @8
            if (c>='a') { // @9
                letters++; // @10
            }
        }
        int digits = n-letters; // @13
        if (abs(letters-digits)>1) { // @14
            return ""; // @15
        }
        int a = letters>=digits ? 0 : 1; // @17
        int b = 1-a; // @18
        string out(n,' '); // @19
        for (char c:s) { // @20
            if (c>='a') { // @21
                out[a] = c; // @22
                a += 2; // @23
            } else { // @24
                out[b] = c; // @25
                b += 2; // @26
            }
        }
        return out; // @29
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=40 && all_of(a.begin(),a.end(),[](char ch){return (ch>='a' && ch<='z') || (ch>='0' && ch<='9');}),"请输入长度为 1 至 40 的小写字母数字串。");
return s.reformat(a);
