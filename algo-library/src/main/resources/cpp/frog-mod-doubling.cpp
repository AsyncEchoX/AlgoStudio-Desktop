class Solution {
public:
    int numWays(int n) { // @5
        int target = n + 1; // @6
        long long mod = 1000000007LL; // @7
        long long a = 0LL; // @8
        long long b = 1LL; // @9
        int bit = 1; // @10
        while (bit <= target / 2) { // @11
            bit *= 2; // @12
        }
        while (bit > 0) { // @14
            long long even = a * ((2 * b - a + mod) % mod) % mod; // @15
            long long odd = (a * a + b * b) % mod; // @16
            if ((target & bit) == 0) { // @17
                a = even; // @18
                b = odd; // @19
            } else { // @20
                a = odd; // @21
                b = (even + odd) % mod; // @22
            }
            bit /= 2; // @24
        }
        return static_cast<int>(a); // @26
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 100, "n 取值为 0 至 100。"s);
return s.numWays(n);
