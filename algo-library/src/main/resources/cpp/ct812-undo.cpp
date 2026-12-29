class Solution {
public:
    string decodeAtIndex(const string& s, int k) { // @5
        long long pos = k - 1; // @6
        long long size = 0; // @7
        int i = 0; // @8
        while (size <= pos) { // @9
            char ch = s[i]; // @10
            if (ch >= 'a') { // @11
                ++size; // @12
            } else { // @13
                size *= ch - '0'; // @14
            }
            ++i; // @16
        }
        while (i > 0) { // @18
            --i; // @19
            char ch = s[i]; // @20
            if (ch >= 'a') { // @21
                --size; // @22
                if (pos == size) { // @23
                    return string(1, ch); // @24
                }
            } else { // @26
                size /= ch - '0'; // @27
                pos %= size; // @28
            }
        }
        return ""; // @31
    }
};
%%
auto a=in.line(); in.range(int(a.size()),2,100);
for(char ch:a) in.check(string("abcdefghijklmnopqrstuvwxyz23456789").find(ch)!=string::npos,"请检查字符串字符。");
int b=in.range(in.num(),1,1000000000);
long long len=0; for(char ch:a) { in.check(ch>='a' || len>0,"首位应为字母。"); if(len<b) len=ch>='a'?len+1:len*(ch-'0'); } in.check(b<=len,"位置超出解码长度。");
return s.decodeAtIndex(a, b);
