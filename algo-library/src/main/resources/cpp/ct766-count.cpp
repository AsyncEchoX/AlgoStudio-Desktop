class Solution {
public:
    int maxDepth(const string& s) { // @5
        int best = 0; // @6
        int d = 0; // @7
        for (int i=0;i<int(s.size());i++) { // @8
            char c=s[i]; // @9
            if (c=='(') { // @10
                d++; // @11
                best=max(best,d); // @12
            } else if (c==')') { // @13
                d--; // @14
            }
        }
        return best; // @17
    }
};
%%
auto a=in.line();
in.check(!a.empty() && a.size()<=100 && a.find_first_not_of("-0123456789+*/()")==string::npos,"需要 1 至 100 个数字、运算符或括号。");
int d=0;
for(char x:a){
    if(x==40)d++;
    if(x==41)d--;
    in.check(d>=0,"多余的右括号。");
}
in.check(d==0,"括号不匹配。");
return s.maxDepth(a);
