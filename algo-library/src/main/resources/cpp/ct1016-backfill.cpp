class Solution {
public:
    string replaceSpaces(const string& S, int length) { // @5
        int end=length; // @6
        for (int i=0;i<length;i++) { // @7
            if (S[i]==' ') { // @8
                end+=2; // @9
            }
        }
        string out(end,' '); // @12
        for (int i=length-1;i>=0;i--) { // @13
            if (S[i]==' ') { // @14
                end-=3; // @15
                out[end]='%'; // @16
                out[end+1]='2'; // @17
                out[end+2]='0'; // @18
            } else { // @19
                end--; // @20
                out[end]=S[i]; // @21
            }
        }
        return out; // @24
    }
};
%%
string a=in.line();
in.check(a.size()<=80 && all_of(a.begin(),a.end(),[](unsigned char c){return c>=32 && c<=126;}),"请输入至多 80 个可打印 ASCII 字符。");
return s.replaceSpaces(a,in.range(in.num(),0,int(a.size())));
