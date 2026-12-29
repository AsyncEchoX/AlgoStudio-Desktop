class Solution {
public:
    bool isLongPressedName(const string& name,const string& typed) { // @5
        int i = 0; // @6
        int j = 0; // @7
        while (i<int(name.size()) && j<int(typed.size())) { // @8
            char c = name[i]; // @9
            int a = i, b = j; // @10
            while (i<int(name.size()) && name[i]==c) { // @11
                i++; // @12
            }
            while (j<int(typed.size()) && typed[j]==c) { // @14
                j++; // @15
            }
            if (j-b<i-a) { // @17
                return false; // @18
            }
        }
        return i==int(name.size()) && j==int(typed.size()); // @21
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=40 && all_of(a.begin(),a.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 40 的小写字母串。");
auto b=in.line();
in.check(int(b.size())>=1 && b.size()<=40 && all_of(b.begin(),b.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 40 的小写字母串。");
return s.isLongPressedName(a,b);
