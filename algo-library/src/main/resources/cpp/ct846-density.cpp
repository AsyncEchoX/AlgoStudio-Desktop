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
        long long scale = 1000000000; // @19
        long long upper = 0; // @20
        for (int i = 0; i < 7; ++i) { // @21
            if (i >= 3 && i < 6) { // @22
                upper -= scale / period[i]; // @23
            } else { // @24
                upper += (scale - 1) / period[i] + 1; // @25
            }
        }
        long long value = max(0, n - 4) * scale / upper; // @28
        long long count = 0; // @29
        for (int i = 0; i < 7; ++i) { // @30
            long long term = value / period[i]; // @31
            if (i >= 3 && i < 6) { // @32
                count -= term; // @33
            } else { // @34
                count += term; // @35
            }
        }
        while (count < n) { // @38
            long long x = (value / a + 1) * a; // @39
            long long y = (value / b + 1) * b; // @40
            long long z = (value / c + 1) * c; // @41
            value = min(x, min(y, z)); // @42
            ++count; // @43
        }
        return int(value); // @45
    }
};
%%
int a=in.range(in.num(),1,1000000000);
int b=in.range(in.num(),1,1000000000);
int c=in.range(in.num(),1,1000000000);
int d=in.range(in.num(),1,1000000000);
in.check(1LL*b*c<=1000000000000000000LL/d && 1LL*a*min({b,c,d})<=2000000000LL,"请检查乘积与演示上界。");
return s.nthUglyNumber(a, b, c, d);
