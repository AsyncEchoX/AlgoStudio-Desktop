class Solution {
public:
    string licenseKeyFormatting(const string& s,int k) { // @5
        string out; // @6
        int n = 0; // @7
        for (char c:s) { // @8
            if (c!='-') { // @9
                n++; // @10
            }
        }
        int left = n%k==0 ? k : n%k; // @13
        for (char c:s) { // @14
            if (c!='-') { // @15
                if (left==0) { // @16
                    out+='-'; // @17
                    left = k; // @18
                }
                out+=char(toupper(c)); // @20
                left--; // @21
            }
        }
        return out; // @24
    }
};
%%
auto a=in.line();
in.check(!a.empty() && a.size()<=80 && a.find_first_not_of("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-")==string::npos,"需要 1 至 80 个英文字母、数字或短横线。");
return s.licenseKeyFormatting(a,in.range(in.num(),1,40));
