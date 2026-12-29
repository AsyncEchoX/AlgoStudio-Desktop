class Solution {
public:
    bool isLongPressedName(const string& name,const string& typed) { // @5
        int i = 0; // @6
        for (int j=0;j<int(typed.size());j++) { // @7
            char c = typed[j]; // @8
            if (i<int(name.size()) && c==name[i]) { // @9
                i++; // @10
            } else if (j==0 || c!=typed[j-1]) { // @11
                return false; // @12
            }
        }
        return i==int(name.size()); // @15
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=40 && all_of(a.begin(),a.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 40 的小写字母串。");
auto b=in.line();
in.check(int(b.size())>=1 && b.size()<=40 && all_of(b.begin(),b.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 40 的小写字母串。");
return s.isLongPressedName(a,b);
