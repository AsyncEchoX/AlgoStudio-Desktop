class Solution {
public:
    int getSum(int a, int b) { // @5
        uint32_t x = uint32_t(a); // @6
        uint32_t y = uint32_t(b); // @7
        uint32_t mask = 1; // @8
        uint32_t carry = 0; // @9
        uint32_t bits = 0; // @10
        while (mask != 0) { // @11
            uint32_t p = x & mask; // @12
            uint32_t q = y & mask; // @13
            bits |= p ^ q ^ carry; // @14
            uint32_t two = (p & q) | (p & carry) | (q & carry); // @15
            carry = two << 1; // @16
            mask <<= 1; // @17
        }
        return static_cast<int32_t>(bits); // @19
    }
};
%%
int x=in.num(),y=in.num();
return s.getSum(x,y);
