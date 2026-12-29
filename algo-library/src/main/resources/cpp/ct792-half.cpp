class Solution {
public:
    int kthGrammar(int n, int k) { // @5
        int value = 0; // @6
        while (n > 1) { // @7
            int half = 1 << (n - 2); // @8
            if (k > half) { // @9
                k -= half; // @10
                value ^= 1; // @11
            }
            --n; // @13
        }
        return value; // @15
    }
};
%%
int a=in.range(in.num(),1,30);
int b=in.range(in.num(),1,536870912);
in.check(b<=(1<<(a-1)),"列号超过行长。");
return s.kthGrammar(a, b);
