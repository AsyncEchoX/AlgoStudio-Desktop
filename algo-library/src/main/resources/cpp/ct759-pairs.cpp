class Solution {
public:
    bool isUnique(const string& s) { // @5
        int n = int(s.size()); // @6
        for (int i=1;i<n;i++) { // @7
            for (int j=0;j<i;j++) { // @8
                if (s[i]==s[j]) { // @9
                    return false; // @10
                }
            }
        }
        return true; // @14
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=0 && a.size()<=100 && all_of(a.begin(),a.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 0 至 100 的小写字母串。");
return s.isUnique(a);
