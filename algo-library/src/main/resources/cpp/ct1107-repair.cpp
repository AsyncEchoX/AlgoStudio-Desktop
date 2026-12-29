class Solution {
public:
    int minimumSwap(string a,string b) { // @5
        int n=a.size(); // @6
        string top=a; // @7
        string bottom=b; // @8
        int moves=0; // @9
        for (int i=0;i<n;i++) { // @10
            if (top[i]!=bottom[i]) { // @11
                int mate=-1; // @12
                for (int j=i+1;j<n;j++) { // @13
                    if (top[j]!=bottom[j]) { // @14
                        mate=j; // @15
                        if (top[j]==top[i]) { // @16
                            break; // @17
                        }
                    }
                }
                if (mate<0) { // @21
                    return -1; // @22
                }
                if (top[i]!=top[mate]) { // @24
                    char tmp=top[i]; // @25
                    top[i]=bottom[i]; // @26
                    bottom[i]=tmp; // @27
                    moves++; // @28
                }
                char saved=top[i]; // @30
                top[i]=bottom[mate]; // @31
                bottom[mate]=saved; // @32
                moves++; // @33
            }
        }
        return moves; // @36
    }
};
%%
auto a=in.line(); in.check(regex_match(a,regex("[xy]{1,40}")),"请输入 1 至 40 个字符，字符集为 xy。");
auto b=in.line(); in.check(regex_match(b,regex("[xy]{1,40}")),"请输入 1 至 40 个字符，字符集为 xy。");
in.check(a.size()==b.size(),"两行长度应相等。"); return s.minimumSwap(a,b);
