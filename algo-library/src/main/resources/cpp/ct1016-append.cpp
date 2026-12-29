class Solution {
public:
    string replaceSpaces(const string& S, int length) { // @5
        string out; // @6
        for (int i=0;i<length;i++) { // @7
            if (S[i]==' ') { // @8
                out+="%20"; // @9
            } else { // @10
                out+=S[i]; // @11
            }
        }
        return out; // @14
    }
};
%%
string a=in.line();
in.check(a.size()<=80 && all_of(a.begin(),a.end(),[](unsigned char c){return c>=32 && c<=126;}),"请输入至多 80 个可打印 ASCII 字符。");
return s.replaceSpaces(a,in.range(in.num(),0,int(a.size())));
