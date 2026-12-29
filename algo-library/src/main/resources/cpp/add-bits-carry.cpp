class Solution {
public:
    int add(int a, int b) { // @5
        long long mask = 4294967295LL; // @6
        long long result = static_cast<long long>(a) & mask; // @7
        long long carry = static_cast<long long>(b) & mask; // @8
        while (carry != 0) { // @9
            long long nextCarry = (result & carry) << 1 & mask; // @10
            result = result ^ carry; // @11
            carry = nextCarry; // @12
        }
        if (result > 2147483647) { // @14
            return ~static_cast<int>(result ^ mask); // @15
        }
        return static_cast<int>(result); // @17
    }
};
%%
auto a = in.num();
auto b = in.num();
in.check(-2147483648LL <= a && a <= 2147483647, "a 取值为 -2147483648 至 2147483647。"s);
in.check(-2147483648LL <= b && b <= 2147483647, "b 取值为 -2147483648 至 2147483647。"s);
return s.add(a, b);
