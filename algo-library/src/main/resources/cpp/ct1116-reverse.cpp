class Solution {
public:
    bool backspaceCompare(const string& a,const string& b) { // @5
        int i=int(a.size())-1; // @6
        int j=int(b.size())-1; // @7
        while (i>=0 || j>=0) { // @8
            i=visible(a,i); // @9
            j=visible(b,j); // @10
            if (i<0 || j<0) { // @11
                return i==j; // @12
            }
            if (a[i]!=b[j]) { // @14
                return false; // @15
            }
            i--; // @17
            j--; // @18
        }
        return true; // @20
    }
    int visible(const string& s,int k) { // @22
        int skip=0; // @23
        while (k>=0) { // @24
            if (s[k]=='#') { // @25
                skip++; // @26
            } else if (skip>0) { // @27
                skip--; // @28
            } else { // @29
                return k; // @30
            }
            k--; // @32
        }
        return -1; // @34
    }
};
%%
auto a=in.line(); in.check(regex_match(a,regex("[a-z#]{1,40}")),"请输入 1 至 40 个字符，字符集为 a-z#。");
auto b=in.line(); in.check(regex_match(b,regex("[a-z#]{1,40}")),"请输入 1 至 40 个字符，字符集为 a-z#。");
return s.backspaceCompare(a,b);
