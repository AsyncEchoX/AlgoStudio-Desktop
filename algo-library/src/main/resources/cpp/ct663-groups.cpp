class Solution {
public:
    uint64_t reverseBits(uint64_t x) { // @5
        uint64_t masks[] = {0x55555555,0x33333333,0x0f0f0f0f,0x00ff00ff,0x0000ffff}; // @6
        int width = 1; // @7
        for (uint64_t mask : masks) { // @8
            uint64_t lo = (x & mask) << width; // @9
            uint64_t hi = (x >> width) & mask; // @10
            x = lo | hi; // @11
            width *= 2; // @12
        }
        return x; // @14
    }
};
%%
auto t=in.line();
in.check(regex_match(t,regex("[0-9]{1,10}")),"需要一至十位十进制数字。");
uint64_t x=stoull(t);
in.check(x<=4294967295ULL,"超出无符号范围。");
return s.reverseBits(x);
