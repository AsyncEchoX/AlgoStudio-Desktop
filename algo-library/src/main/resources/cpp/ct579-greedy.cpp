class Solution {
public:
    string strWithout3a3b(int a, int b) { // @5
        bool preferA = a >= b; // @6
        string out; // @7
        while (a + b > 0) { // @8
            bool useA = a > b || (a == b && preferA); // @9
            int n = int(out.size()); // @10
            if (n >= 2 && out[n-1] == out[n-2]) { // @11
                useA = out[n-1] == 'b'; // @12
            }
            if (useA) { // @14
                out.push_back('a'); // @15
                --a; // @16
            } else { // @17
                out.push_back('b'); // @18
                --b; // @19
            }
        }
        return out; // @22
    }
};
%%
int a=in.range(in.num(),0,40);
int b=in.range(in.num(),0,40);
in.check(a+b>0 && max(a,b)<=2*(min(a,b)+1),"无法得到非空合法字符串。");
return s.strWithout3a3b(a,b);
