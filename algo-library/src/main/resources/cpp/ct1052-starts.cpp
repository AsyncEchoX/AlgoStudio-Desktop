class Solution {
public:
    int countSegments(const string& s) { // @5
        int count=0; // @6
        for (int i=0;i<int(s.size());i++) { // @7
            if (s[i]!=' ') { // @8
                if (i==0 || s[i-1]==' ') { // @9
                    count++; // @10
                }
            }
        }
        return count; // @14
    }
};
%%
string a=in.line();
in.check(a.size()<=80 && all_of(a.begin(),a.end(),[](unsigned char c){return c>=32 && c<=126;}),"请输入至多 80 个可打印 ASCII 字符。");
return s.countSegments(a);
