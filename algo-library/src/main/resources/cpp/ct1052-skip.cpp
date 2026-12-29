class Solution {
public:
    int countSegments(const string& s) { // @5
        int count=0; // @6
        int i=0; // @7
        int n=s.size(); // @8
        while (i<n) { // @9
            while (i<n && s[i]==' ') { // @10
                i++; // @11
            }
            if (i<n) { // @13
                count++; // @14
                while (i<n && s[i]!=' ') { // @15
                    i++; // @16
                }
            }
        }
        return count; // @20
    }
};
%%
string a=in.line();
in.check(a.size()<=80 && all_of(a.begin(),a.end(),[](unsigned char c){return c>=32 && c<=126;}),"请输入至多 80 个可打印 ASCII 字符。");
return s.countSegments(a);
