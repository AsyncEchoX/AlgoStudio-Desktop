class Solution {
public:
    int countNumbersWithUniqueDigits(int n) { // @5
        int total = 1; // @6
        int ways = 1; // @7
        for (int width = 1; width <= n; ++width) { // @8
            int choices = 11 - width; // @9
            if (width == 1) { // @10
                choices = 9; // @11
            }
            ways *= choices; // @13
            total += ways; // @14
        }
        return total; // @16
    }
};
%%
int a=in.range(in.num(),0,8);
return s.countNumbersWithUniqueDigits(a);
