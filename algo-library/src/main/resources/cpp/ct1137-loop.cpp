class Solution {
public:
    int addDigits(int num) { // @5
        int value = num; // @6
        while (value >= 10) { // @7
            int sum = 0; // @8
            while (value > 0) { // @9
                int digit = value % 10; // @10
                sum += digit; // @11
                value /= 10; // @12
            }
            value = sum; // @14
        }
        return value; // @16
    }
};
%%
int a=in.range(in.num(),0,2147483647);
return s.addDigits(a);
