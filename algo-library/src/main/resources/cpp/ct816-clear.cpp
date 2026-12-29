class Solution {
public:
    int rangeBitwiseAnd(int left, int right) { // @5
        int next = right; // @6
        while (right > left) { // @7
            next = right & (right - 1); // @8
            right = next; // @9
        }
        return right; // @11
    }
};
%%
int a=in.range(in.num(),0,2147483647);
int b=in.range(in.num(),0,2147483647);
in.check(a<=b,"左端不能超过右端。");
return s.rangeBitwiseAnd(a, b);
