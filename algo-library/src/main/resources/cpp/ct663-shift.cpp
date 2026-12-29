class Solution {
public:
    uint64_t reverseBits(uint64_t x) { // @5
        uint64_t answer = 0; // @6
        for (int i = 0; i < 32; ++i) { // @7
            uint64_t bit = x & 1; // @8
            answer = (answer << 1) | bit; // @9
            x >>= 1; // @10
        }
        return answer; // @12
    }
};
%%
auto t=in.line();
in.check(regex_match(t,regex("[0-9]{1,10}")),"需要一至十位十进制数字。");
uint64_t x=stoull(t);
in.check(x<=4294967295ULL,"超出无符号范围。");
return s.reverseBits(x);
