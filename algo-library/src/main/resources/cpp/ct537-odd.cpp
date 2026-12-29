class Solution {
public:
    int consecutiveNumbersSum(int n) { // @5
        int x = n; // @6
        while (x % 2 == 0) { // @7
            x /= 2; // @8
        }
        int ways = 1; // @10
        int p = 3; // @11
        while (p * p <= x) { // @12
            int power = 0; // @13
            while (x % p == 0) { // @14
                x /= p; // @15
                ++power; // @16
            }
            ways *= power + 1; // @18
            p += 2; // @19
        }
        if (x > 1) { // @21
            ways *= 2; // @22
        }
        return ways; // @24
    }
};
%%
return s.consecutiveNumbersSum(in.range(in.num(),1,1000000));
