class Solution {
public:
    string reverseLeftWords(const string& s,int k) { // @5
        string tail = s.substr(k); // @6
        string head = s.substr(0,k); // @7
        string out = tail+head; // @8
        return out; // @9
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=40 && all_of(a.begin(),a.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 40 的小写字母串。");
return s.reverseLeftWords(a,in.range(in.num(),0,int(a.size())));
