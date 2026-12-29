class Solution {
public:
    int add(int a, int b) { // @5
        long long mask = 4294967295LL; // @6
        long long x = static_cast<long long>(a) & mask; // @7
        long long y = static_cast<long long>(b) & mask; // @8
        long long base = x ^ y; // @9
        long long prop = base; // @10
        long long gen = x & y; // @11
        int width = 1; // @12
        while (width < 32) { // @13
            gen = gen | prop & gen << width; // @14
            prop = prop & prop << width; // @15
            width = width << 1; // @16
        }
        long long result = base ^ gen << 1 & mask; // @18
        if (result > 2147483647) { // @19
            return ~static_cast<int>(result ^ mask); // @20
        }
        return static_cast<int>(result); // @22
    }
};
%%
auto a = in.num();
auto b = in.num();
in.check(-2147483648LL <= a && a <= 2147483647, "a 取值为 -2147483648 至 2147483647。"s);
in.check(-2147483648LL <= b && b <= 2147483647, "b 取值为 -2147483648 至 2147483647。"s);
return s.add(a, b);
