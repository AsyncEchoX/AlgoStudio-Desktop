class Solution {
public:
    int maxDepth(const string& s) { // @5
        int best = 0; // @6
        string pairs; // @7
        for (char c:s) if(c=='(' || c==')') pairs+=c; // 仅保留括号。
        while (!pairs.empty()) { // @8
            string next; // 保存本轮剩余字符。
            for(size_t i=0;i<pairs.size();i++){ // 只检查原串相邻位置。
                if(pairs.compare(i,2,"()")==0) ++i; // 跳过一对。
                else next+=pairs[i]; // 普通括号保留。
            } // 结束本轮。
            pairs.swap(next); // @9
            next.clear(); // @10
            best++; // @11
        }
        return best; // @13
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
