class Solution {
public:
    int kthFactor(int n, int k) { // @5
        int d = 1; // @6
        while (d * d <= n) { // @7
            if (n % d == 0) { // @8
                --k; // @9
                if (k == 0) { // @10
                    return d; // @11
                }
            }
            ++d; // @14
        }
        --d; // @16
        while (d >= 1) { // @17
            if (n % d == 0 && d * d != n) { // @18
                int other = n / d; // @19
                --k; // @20
                if (k == 0) { // @21
                    return other; // @22
                }
            }
            --d; // @25
        }
        return -1; // @27
    }
};
%%
int a=in.range(in.num(),1,1000);
int b=in.range(in.num(),1,1000);
return s.kthFactor(a, b);
