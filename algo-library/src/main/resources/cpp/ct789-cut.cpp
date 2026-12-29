class Solution {
public:
    int cuttingRope(int n) { // @5
        int mod = 1000000007; // @6
        if (n <= 3) { // @7
            return n - 1; // @8
        }
        long long product = 1; // @10
        while (n > 4) { // @11
            product = product * 3 % mod; // @12
            n -= 3; // @13
        }
        product = product * n % mod; // @15
        return int(product); // @16
    }
};
%%
int a=in.range(in.num(),2,1000);
return s.cuttingRope(a);
