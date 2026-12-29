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
        long long lo = 1; // @14
        long long hi = 1LL * n * min(a, b); // @15
        while (lo < hi) { // @16
            long long mid = (lo + hi) / 2; // @17
            long long count = mid / a + mid / b - mid / unit; // @18
            if (count < n) { // @19
                lo = mid + 1; // @20
            }
            else { // @22
                hi = mid; // @23
            }
        }
        return int(lo % 1000000007); // @26
    }
};
%%
int n=in.range(in.num(),1,1000000000);
int a=in.range(in.num(),2,40000);
int b=in.range(in.num(),2,40000);
return s.nthMagicalNumber(n,a,b);
