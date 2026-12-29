class Solution {
public:
    string strWithout3a3b(int a, int b) { // @5
        bool preferA = a >= b; // @6
        string out; // @7
        char x = preferA ? 'a' : 'b'; // @8
        char y = preferA ? 'b' : 'a'; // @9
        int high = max(a,b), low = min(a,b); // @10
        while (low > 0) { // @11
            if (high > low) { // @12
                out.push_back(x); // @13
                --high; // @14
            }
            out.push_back(x); out.push_back(y); // @16
            --high; // @17
            --low; // @18
        }
        while (high > 0) { // @20
            out.push_back(x); // @21
            --high; // @22
        }
        return out; // @24
    }
};
%%
int a=in.range(in.num(),0,40);
int b=in.range(in.num(),0,40);
in.check(a+b>0 && max(a,b)<=2*(min(a,b)+1),"无法得到非空合法字符串。");
return s.strWithout3a3b(a,b);
