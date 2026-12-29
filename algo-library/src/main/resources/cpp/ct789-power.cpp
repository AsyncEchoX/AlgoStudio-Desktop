class Solution {
public:
    int cuttingRope(int n) { // @5
        int mod = 1000000007; // @6
        if (n <= 3) { // @7
            return n - 1; // @8
        }
        int exp = n / 3; // @10
        long long ans = 1; // @11
        if (n % 3 == 1) { // @12
            --exp; // @13
            ans = 4; // @14
        } else { // @15
            if (n % 3 == 2) { // @16
                ans = 2; // @17
            }
        }
        long long base = 3; // @20
        while (exp > 0) { // @21
            if (exp % 2 == 1) { // @22
                ans = ans * base % mod; // @23
            }
            base = base * base % mod; // @25
            exp /= 2; // @26
        }
        return int(ans); // @28
    }
};
%%
int a=in.range(in.num(),2,1000);
return s.cuttingRope(a);
