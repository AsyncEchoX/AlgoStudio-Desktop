class Solution {
public:
    int fib(int n) { // @5
        int a = 0; // @6
        int b = 1; // @7
        int bit = 1; // @8
        while (bit <= n / 2) { // @9
            bit *= 2; // @10
        }
        while (bit > 0) { // @12
            int even = a * (2 * b - a); // @13
            int odd = a * a + b * b; // @14
            if ((n & bit) == 0) { // @15
                a = even; // @16
                b = odd; // @17
            } else { // @18
                a = odd; // @19
                b = even + odd; // @20
            }
            bit /= 2; // @22
        }
        return a; // @24
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 30, "n 取值为 0 至 30。"s);
return s.fib(n);
