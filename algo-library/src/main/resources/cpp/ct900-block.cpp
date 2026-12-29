class Solution {
public:
    int read(char* buf,int n) { // @5
        char tmp[4]{}; // @6
        int written = 0; // @7
        while (written<n) { // @8
            int got = read4(tmp); // @9
            int take = min(got,n-written); // @10
            for (int i=0;i<take;i++) { // @11
                buf[written+i] = tmp[i]; // @12
            }
            written += take; // @14
            if (got<4) { // @15
                break; // @16
            }
        }
        return written; // @19
    }
    string source; // @21
    int offset = 0; // @22
    int read4(char* tmp) { // @23
        int k = 0; // @24
        while (k<4 && offset<int(source.size())) { // @25
            tmp[k] = source[offset]; // @26
            k++; // @27
            offset++; // @28
        }
        return k; // @30
    }
};
%%
s.source=in.line();
in.check(s.source.size()<=60 && all_of(s.source.begin(),s.source.end(),[](unsigned char x){return (x>='a' && x<='z') || (x>='A' && x<='Z') || (x>='0' && x<='9');}),"文件至多 60 个英文字母或数字。");
int n=in.range(in.num(),0,64);
vector<char> buf(n);
int k=s.read(buf.data(),n);
in.check(k>=0 && k<=n,"读入数量无效。");
return to_string(k)+"#"+string(buf.begin(),buf.begin()+k);
