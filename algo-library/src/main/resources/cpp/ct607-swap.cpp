class Solution {
public:
    string reverseStr(string s, int k) { // @5
        int n = int(s.size()); // @6
        string a = s; // @7
        for (int base = 0; base < n; base += 2 * k) { // @8
            int i = base, j = min(n, base + k) - 1; // @9
            while (i < j) { // @10
                char old = a[i]; // @11
                a[i] = a[j]; // @12
                a[j] = old; // @13
                i++; // @14
                j--; // @15
            }
        }
        return a; // @18
    }
};
%%
string a=in.line();
in.check(!a.empty() && a.size()<=60 && all_of(a.begin(),a.end(),[](char c){return c>='a'&&c<='z';}),"请输入小写字母。");
return s.reverseStr(a,in.range(in.num(),1,60));
