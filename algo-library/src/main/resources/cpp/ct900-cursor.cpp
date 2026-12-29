class Solution {
public:
    int read(char* buf,int n) { // @5
        char tmp[4]{}; // @6
        int written = 0; // @7
        int pos = 0; // @8
        int limit = 0; // @9
        while (written<n) { // @10
            if (pos==limit) { // @11
                limit = read4(tmp); // @12
                pos = 0; // @13
                if (limit==0) { // @14
                    break; // @15
                }
            }
            buf[written] = tmp[pos]; // @18
            pos++; // @19
            written++; // @20
        }
        return written; // @22
    }
    string source; // @24
    int offset = 0; // @25
    int read4(char* tmp) { // @26
        int k = 0; // @27
        while (k<4 && offset<int(source.size())) { // @28
            tmp[k] = source[offset]; // @29
            k++; // @30
            offset++; // @31
        }
        return k; // @33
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
