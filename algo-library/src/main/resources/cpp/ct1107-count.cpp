class Solution {
public:
    int minimumSwap(string a,string b) { // @5
        int n=a.size(); // @6
        int xy=0; // @7
        int yx=0; // @8
        for (int i=0;i<n;i++) { // @9
            if (a[i]!=b[i]) { // @10
                if (a[i]=='x') { // @11
                    xy++; // @12
                } else { // @13
                    yx++; // @14
                }
            }
        }
        if ((xy+yx)%2==1) { // @18
            return -1; // @19
        }
        int pairs=xy/2+yx/2; // @21
        return pairs+2*(xy%2); // @22
    }
};
%%
auto a=in.line(); in.check(regex_match(a,regex("[xy]{1,40}")),"请输入 1 至 40 个字符，字符集为 xy。");
auto b=in.line(); in.check(regex_match(b,regex("[xy]{1,40}")),"请输入 1 至 40 个字符，字符集为 xy。");
in.check(a.size()==b.size(),"两行长度应相等。"); return s.minimumSwap(a,b);
