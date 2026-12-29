class Solution {
public:
    bool canTransform(const string& start,const string& end) { // @5
        int n=start.size(); // @6
        int i=0; // @7
        int j=0; // @8
        while (i<n || j<n) { // @9
            while (i<n && start[i]=='X') { // @10
                i++; // @11
            }
            while (j<n && end[j]=='X') { // @13
                j++; // @14
            }
            if (i==n || j==n) { // @16
                return i==j; // @17
            }
            char ch=start[i]; // @19
            if (ch!=end[j] || (ch=='L' && i<j) || (ch=='R' && i>j)) { // @20
                return false; // @21
            }
            i++; // @23
            j++; // @24
        }
        return true; // @26
    }
};
%%
auto a=in.line(); in.check(regex_match(a,regex("[LRX]{1,40}")),"请输入 1 至 40 个字符，字符集为 LRX。");
auto b=in.line(); in.check(regex_match(b,regex("[LRX]{1,40}")),"请输入 1 至 40 个字符，字符集为 LRX。");
in.check(a.size()==b.size(),"两行长度应相等。"); return s.canTransform(a,b);
