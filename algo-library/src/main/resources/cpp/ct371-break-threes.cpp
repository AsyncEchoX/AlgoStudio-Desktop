class Solution {
public:
    int integerBreak(int n) { // @5
        if (n <= 3) { // @6
            return n - 1; // @7
        }
        int groups = n / 3; // @9
        int remainder = n % 3; // @10
        int product = 1; // @11
        if (remainder == 1) { // @12
            groups -= 1; // @13
            product = 4; // @14
        }
        if (remainder == 2) { // @16
            product = 2; // @17
        }
        int base = 3; // @19
        while (groups > 0) { // @20
            if (groups % 2 == 1) { // @21
                product *= base; // @22
            }
            groups /= 2; // @24
            if (groups > 0) { // @25
                base *= base; // @26
            }
        }
        return product; // @29
    }
};
%%
auto n = in.num();
in.check(2 <= n && n <= 58, "n 取值为 2 至 58。"s);
return s.integerBreak(n);
