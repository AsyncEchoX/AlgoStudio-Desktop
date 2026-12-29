class Solution {
public:
    int nthMagicalNumber(int n, int a, int b) { // @5
        int x = a; // @6
        int y = b; // @7
        while (y > 0) { // @8
            int rem = x % y; // @9
            x = y; // @10
            y = rem; // @11
        }
        int unit = a / x * b; // @13
        int size = unit / a + unit / b - 1; // @14
        int blocks = (n - 1) / size; // @15
        int skip = (n - 1) % size; // @16
        int p = a; // @17
        int q = b; // @18
        int i = 0; // @19
        int stride = 1 + skip / 128; // @20
        while (i < skip) { // @21
            int stop = min(skip, i + stride); // @22
            while (i < stop) { // @23
                int z = min(p, q); // @24
                if (p == z) { // @25
                    p += a; // @26
                }
                if (q == z) { // @28
                    q += b; // @29
                }
                i += 1; // @31
            }
        }
        long long answer = 1LL * blocks * unit + min(p,q); // @34
        return int(answer % 1000000007); // @35
    }
};
%%
int n=in.range(in.num(),1,1000000000);
int a=in.range(in.num(),2,40000);
int b=in.range(in.num(),2,40000);
return s.nthMagicalNumber(n,a,b);
