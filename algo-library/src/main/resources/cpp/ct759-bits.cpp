class Solution {
public:
    bool isUnique(const string& s) { // @5
        int n = int(s.size()); // @6
        int mask = 0; // @7
        for (int i=0;i<n;i++) { // @8
            int bit = 1 << (s[i]-'a'); // @9
            if ((mask & bit) != 0) { // @10
                return false; // @11
            }
            mask |= bit; // @13
        }
        return true; // @15
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=0 && a.size()<=100 && all_of(a.begin(),a.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 0 至 100 的小写字母串。");
return s.isUnique(a);
