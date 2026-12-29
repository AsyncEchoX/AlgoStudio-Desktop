class Solution {
public:
    int findDerangement(int n) { // @5
        int mod = 1000000007; // @6
        long long total = 0; // @7
        long long term = 1; // @8
        for (int k = n; k >= 0; --k) { // @9
            if (k % 2 == 0) { // @10
                total = (total + term) % mod; // @11
            } else { // @12
                total = (total + mod - term) % mod; // @13
            }
            term = term * k % mod; // @15
        }
        return int(total); // @17
    }
};
%%
int a=in.range(in.num(),1,4000);
return s.findDerangement(a);
