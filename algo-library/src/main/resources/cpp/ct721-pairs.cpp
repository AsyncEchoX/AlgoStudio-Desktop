class Solution {
public:
    bool buddyStrings(const string& a,const string& b) { // @5
        int n = int(a.size()); // @6
        if (n != int(b.size())) { // @7
            return false; // @8
        }
        string s = a; // @10
        for (int i = 0; i < n; i++) { // @11
            for (int j = i+1; j < n; j++) { // @12
                char temp = s[i]; // @13
                s[i] = s[j]; // @14
                s[j] = temp; // @15
                bool ok = s==b; // @16
                s[j] = s[i]; // @17
                s[i] = temp; // @18
                if (ok) { // @19
                    return true; // @20
                }
            }
        }
        return false; // @24
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=40 && all_of(a.begin(),a.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 40 的小写字母串。");
auto b=in.line();
in.check(int(b.size())>=1 && b.size()<=40 && all_of(b.begin(),b.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 40 的小写字母串。");
return s.buddyStrings(a,b);
