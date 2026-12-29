class Solution {
public:
    bool canTransform(const string& start,const string& end) { // @5
        int n=start.size(); // @6
        string a=start; // @7
        erase(a,'X'); // 从副本删除全部空位。
        string b=end; // @8
        erase(b,'X'); // 从副本删除全部空位。
        if (a!=b) { // @9
            return false; // @10
        }
        int left=0; // @12
        int right=0; // @13
        for (int i=0;i<n;i++) { // @14
            char x=start[i]; // @15
            char y=end[i]; // @16
            left+=(y=='L')-(x=='L'); // @17
            right+=(x=='R')-(y=='R'); // @18
            if (left<0 || right<0) { // @19
                return false; // @20
            }
        }
        return true; // @23
    }
};
%%
auto a=in.line(); in.check(regex_match(a,regex("[LRX]{1,40}")),"请输入 1 至 40 个字符，字符集为 LRX。");
auto b=in.line(); in.check(regex_match(b,regex("[LRX]{1,40}")),"请输入 1 至 40 个字符，字符集为 LRX。");
in.check(a.size()==b.size(),"两行长度应相等。"); return s.canTransform(a,b);
