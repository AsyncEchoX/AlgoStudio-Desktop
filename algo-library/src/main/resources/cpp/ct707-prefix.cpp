class Solution {
public:
    int integerReplacement(int n) { // @5
        int bit = int(bit_floor(unsigned(n)) >> 1); // @6
        int cost = 0; // @7
        int after = 1; // @8
        while (bit > 0) { // @9
            int odd = 2 + min(cost, after); // @10
            if ((n & bit) == 0) { // @11
                ++cost; // @12
                after = odd; // @13
            } else { // @14
                cost = odd; // @15
                ++after; // @16
            }
            bit >>= 1; // @18
        }
        return cost; // @20
    }
};
%%
int a=in.range(in.num(),1,2147483647);
return s.integerReplacement(a);
