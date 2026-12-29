class Solution {
public:
    bool hasAlternatingBits(int n) { // @5
        int prev = n & 1; // @6
        while (n>1) { // @7
            n >>= 1; // @8
            int bit = n & 1; // @9
            if (prev==bit) { // @10
                return false; // @11
            }
            prev = bit; // @13
        }
        return true; // @15
    }
};
%%
return s.hasAlternatingBits(in.range(in.num(),1,2147483647));
