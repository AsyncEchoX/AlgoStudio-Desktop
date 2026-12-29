class Solution {
public:
    int multiply(int a, int bval) { // @5
        int small = std::min(a, bval); // @6
        int large = std::max(a, bval); // @7
        int result = half(small, large); // @8
        return result; // @9
    }

    int half(int count, int value) { // @12
        if (count == 0) { // @13
            return 0; // @14
        }
        if (count == 1) { // @16
            return value; // @17
        }
        int part = half(count >> 1, value); // @19
        int total = part + part; // @20
        if ((count & 1) != 0) { // @21
            total += value; // @22
        }
        return total; // @24
    }
};
%%
auto a = in.num();
auto bval = in.num();
in.check(0 <= a && a <= 46340, "a 取值为 0 至 46340。"s);
in.check(0 <= bval && bval <= 46340, "bval 取值为 0 至 46340。"s);
return s.multiply(a, bval);
