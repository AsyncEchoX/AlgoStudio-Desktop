class Solution {
public:
    bool isFlipedString(const string& a,const string& b) { // @5
        int n = a.size(); // @6
        if (n!=int(b.size())) { // @7
            return false; // @8
        }
        if (n==0) { // @10
            return true; // @11
        }
        for (int start=0;start<n;start++) { // @13
            bool ok = true; // @14
            for (int i=0;i<n;i++) { // @15
                int j = (start+i)%n; // @16
                if (a[j]!=b[i]) { // @17
                    ok = false; // @18
                    break; // @19
                }
            }
            if (ok) { // @22
                return true; // @23
            }
        }
        return false; // @26
    }
};
%%
string a=in.line();
in.check(a.size()<=40 && all_of(a.begin(),a.end(),[](unsigned char c){return c>=32 && c<=126;}),"请输入至多 40 个可打印 ASCII 字符。");
string b=in.line();
in.check(b.size()<=40 && all_of(b.begin(),b.end(),[](unsigned char c){return c>=32 && c<=126;}),"请输入至多 40 个可打印 ASCII 字符。");
return s.isFlipedString(a,b);
