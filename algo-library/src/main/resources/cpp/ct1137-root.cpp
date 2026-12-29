class Solution {
public:
    int addDigits(int num) { // @5
        int value = num; // @6
        if (value == 0) { // @7
            return 0; // @8
        }
        int root = (value - 1) % 9 + 1; // @10
        return root; // @11
    }
};
%%
int a=in.range(in.num(),0,2147483647);
return s.addDigits(a);
