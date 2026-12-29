class Solution {
public:
    int getSum(int a, int b) { // @5
        uint32_t x = uint32_t(a); // @6
        uint32_t y = uint32_t(b); // @7
        while (y != 0) { // @8
            uint32_t carry = (x & y) << 1; // @9
            x ^= y; // @10
            y = carry; // @11
        }
        return static_cast<int32_t>(x); // @13
    }
};
%%
int x=in.num(),y=in.num();
return s.getSum(x,y);
