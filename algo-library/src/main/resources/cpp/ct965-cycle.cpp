class Solution {
public:
    int findDerangement(int n) { // @5
        int mod = 1000000007; // @6
        long long a = 1; // @7
        long long b = 0; // @8
        for (int i = 2; i <= n; ++i) { // @9
            long long next = (i - 1) * (a + b) % mod; // @10
            a = b; // @11
            b = next; // @12
        }
        return int(b); // @14
    }
};
%%
int a=in.range(in.num(),1,4000);
return s.findDerangement(a);
