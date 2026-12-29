class Solution {
public:
    string licenseKeyFormatting(const string& s,int k) { // @5
        string out; // @6
        int used = 0; // @7
        for (int i=int(s.size())-1;i>=0;i--) { // @8
            char c=s[i]; // @9
            if (c!='-') { // @10
                if (used==k) { // @11
                    out+='-'; // @12
                    used = 0; // @13
                }
                out+=char(toupper(c)); // @15
                used++; // @16
            }
        }
        reverse(out.begin(),out.end()); // 恢复字符顺序。
        return out; // @19
    }
};
%%
auto a=in.line();
in.check(!a.empty() && a.size()<=80 && a.find_first_not_of("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-")==string::npos,"需要 1 至 80 个英文字母、数字或短横线。");
return s.licenseKeyFormatting(a,in.range(in.num(),1,40));
