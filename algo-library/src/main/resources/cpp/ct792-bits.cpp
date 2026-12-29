class Solution {
public:
    int kthGrammar(int n, int k) { // @5
        int value = 0; // @6
        int x = k - 1; // @7
        while (x > 0) { // @8
            value ^= 1; // @9
            x &= x - 1; // @10
        }
        return value; // @12
    }
};
%%
int a=in.range(in.num(),1,30);
int b=in.range(in.num(),1,536870912);
in.check(b<=(1<<(a-1)),"列号超过行长。");
return s.kthGrammar(a, b);
