class Solution {
public:
    string reverseLeftWords(const string& s,int k) { // @5
        int n = s.size(); // @6
        string out; // @7
        for (int i=0;i<n;i++) { // @8
            int j = (i+k)%n; // @9
            out.push_back(s[j]); // @10
        }
        return out; // @12
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=40 && all_of(a.begin(),a.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 40 的小写字母串。");
return s.reverseLeftWords(a,in.range(in.num(),0,int(a.size())));
