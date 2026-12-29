class Solution {
public:
    string reverseStr(string s, int k) { // @5
        int n = int(s.size()); // @6
        string out; // @7
        for (int i = 0; i < n; i++) { // @8
            int base = i / (2 * k) * (2 * k); // @9
            int end = min(n, base + k); // @10
            int src = i < end ? base + end - 1 - i : i; // @11
            out.push_back(s[src]); // @12
        }
        return out; // @14
    }
};
%%
string a=in.line();
in.check(!a.empty() && a.size()<=60 && all_of(a.begin(),a.end(),[](char c){return c>='a'&&c<='z';}),"请输入小写字母。");
return s.reverseStr(a,in.range(in.num(),1,60));
