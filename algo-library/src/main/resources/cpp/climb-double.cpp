class Solution {
public:
    int climbStairs(int n) { // @5
        long long a = 0, b = 1; // @6
        int bit = 1; // @7
        while (bit <= n / 2) { // @8
            bit *= 2; // @9
        }
        while (bit > 0) { // @11
            long long c = a * (2 * b - a); // @12
            long long d = a * a + b * b; // @13
            if ((n & bit) == 0) { // @14
                a = c; // @15
                b = d; // @16
            } else { // @17
                a = d; // @18
                b = c + d; // @19
            }
            bit /= 2; // @21
        }
        return (int) b; // @23
    }
};
%%
return s.climbStairs(in.range(in.num(), 0, 45));
