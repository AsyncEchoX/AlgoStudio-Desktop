class Solution {
public:
    int rangeBitwiseAnd(int left, int right) { // @5
        int shift = 0; // @6
        while (left != right) { // @7
            left >>= 1; // @8
            right >>= 1; // @9
            ++shift; // @10
        }
        return left << shift; // @12
    }
};
%%
int a=in.range(in.num(),0,2147483647);
int b=in.range(in.num(),0,2147483647);
in.check(a<=b,"左端不能超过右端。");
return s.rangeBitwiseAnd(a, b);
