class Solution {
public:
    int divide(int dividend, int divisor) { // @5
        bool negative = (dividend < 0) != (divisor < 0); // @6
        long long rest = std::abs(static_cast<long long>(dividend)); // @7
        long long base = std::abs(static_cast<long long>(divisor)); // @8
        long long quotient = static_cast<long long>(0); // @9
        while (rest >= base) { // @10
            long long chunk = base; // @11
            long long units = static_cast<long long>(1); // @12
            while (chunk + chunk <= rest) { // @13
                chunk += chunk; // @14
                units += units; // @15
            }
            rest -= chunk; // @17
            quotient += units; // @18
        }
        if (negative) { // @20
            return static_cast<int>(-quotient); // @21
        }
        if (quotient > 2147483647) { // @23
            return 2147483647; // @24
        }
        return static_cast<int>(quotient); // @26
    }
};
%%
auto dividend = in.num();
auto divisor = in.num();
in.check(divisor != 0, "除数不得为零。"s);
return s.divide(dividend, divisor);
