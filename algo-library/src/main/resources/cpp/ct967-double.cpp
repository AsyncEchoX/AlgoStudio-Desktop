class Solution {
public:
    bool isFlipedString(const string& a,const string& b) { // @5
        int n = a.size(); // @6
        if (n!=int(b.size())) { // @7
            return false; // @8
        }
        string both = a+a; // @10
        bool ok = both.find(b)!=string::npos; // @11
        return ok; // @12
    }
};
%%
string a=in.line();
in.check(a.size()<=40 && all_of(a.begin(),a.end(),[](unsigned char c){return c>=32 && c<=126;}),"请输入至多 40 个可打印 ASCII 字符。");
string b=in.line();
in.check(b.size()<=40 && all_of(b.begin(),b.end(),[](unsigned char c){return c>=32 && c<=126;}),"请输入至多 40 个可打印 ASCII 字符。");
return s.isFlipedString(a,b);
