class Solution {
public:
    int nthUglyNumber(int n, int a, int b, int c) { // @5
        vector<long long> period = {a, b, c, 0, 0, 0, 0}; // @6
        for (int i = 3; i < 7; ++i) { // @7
            long long u = period[i - 3]; // @8
            long long v = period[i == 6 ? 2 : (i - 2) % 3]; // @9
            long long x = u; // @10
            long long y = v; // @11
            while (y != 0) { // @12
                long long rem = x % y; // @13
                x = y; // @14
                y = rem; // @15
            }
            period[i] = u / x * v; // @17
        }
        long long lo = 1; // @19
        long long hi = 1LL * n * min({a, b, c}); // @20
        while (lo < hi) { // @21
            long long value = (lo + hi) / 2; // @22
            long long count = 0; // @23
            for (int i = 0; i < 7; ++i) { // @24
                long long term = value / period[i]; // @25
                if (i >= 3 && i < 6) { // @26
                    count -= term; // @27
                } else { // @28
                    count += term; // @29
                }
            }
            if (count >= n) { // @32
                hi = value; // @33
            } else { // @34
                lo = value + 1; // @35
            }
        }
        return int(lo); // @38
    }
};
%%
int a=in.range(in.num(),1,1000000000);
int b=in.range(in.num(),1,1000000000);
int c=in.range(in.num(),1,1000000000);
int d=in.range(in.num(),1,1000000000);
in.check(1LL*b*c<=1000000000000000000LL/d && 1LL*a*min({b,c,d})<=2000000000LL,"请检查乘积与演示上界。");
return s.nthUglyNumber(a, b, c, d);
