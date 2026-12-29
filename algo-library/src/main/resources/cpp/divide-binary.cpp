class Solution {
public:
    int divide(int dividend, int divisor) { // @5
        bool negative = (dividend < 0) != (divisor < 0); // @6
        long long rest = std::abs(static_cast<long long>(dividend)); // @7
        long long base = std::abs(static_cast<long long>(divisor)); // @8
        long long quotient = static_cast<long long>(0); // @9
        for (int bit = 31; bit > -1; --bit) { // @10
            long long chunk = base << bit; // @11
            if (rest >= chunk) { // @12
                rest -= chunk; // @13
                quotient += static_cast<long long>(1) << bit; // @14
            }
        }
        if (negative) { // @17
            return static_cast<int>(-quotient); // @18
        }
        if (quotient > 2147483647) { // @20
            return 2147483647; // @21
        }
        return static_cast<int>(quotient); // @23
    }
};
%%
auto dividend = in.num();
auto divisor = in.num();
in.check(divisor != 0, "除数不得为零。"s);
return s.divide(dividend, divisor);
