class Solution {
public:
    int multiply(int a, int bval) { // @5
        int small = std::min(a, bval); // @6
        int large = std::max(a, bval); // @7
        int result = accumulateBits(small, large, 0); // @8
        return result; // @9
    }

    int accumulateBits(int count, int value, int total) { // @12
        if (count == 0) { // @13
            return total; // @14
        }
        if (count == 1) { // @16
            return total + value; // @17
        }
        if ((count & 1) != 0) { // @19
            total += value; // @20
        }
        int answer = accumulateBits(count >> 1, value << 1, total); // @22
        return answer; // @23
    }
};
%%
auto a = in.num();
auto bval = in.num();
in.check(0 <= a && a <= 46340, "a 取值为 0 至 46340。"s);
in.check(0 <= bval && bval <= 46340, "bval 取值为 0 至 46340。"s);
return s.multiply(a, bval);
