class Solution {
public:
    int mySqrt(int x) { // @5
        if (x == 0) { // @6
            return 0; // @7
        }
        int bits = bit_width(unsigned(x)); // @9
        int r = 1 << ((bits + 1) / 2); // @10
        int q = x / r; // @11
        while (r > q) { // @12
            r = (r + q) / 2; // @13
            q = x / r; // @14
        }
        return r; // @16
    }
};
%%
return s.mySqrt(in.range(in.num(),0,INT_MAX));
