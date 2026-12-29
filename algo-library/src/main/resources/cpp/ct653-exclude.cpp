class Solution {
public:
    int numRollsToTarget(int n, int k, int target) { // @5
        int mod = 1000000007; // @6
        long long choose = 1; // @7
        long long ans = 0; // @8
        for (int j = 0; j <= n; ++j) { // @9
            int top = target - 1 - j * k; // @10
            if (top >= n - 1) { // @11
                long long ways = 1; // @12
                for (int i = 1; i < n; ++i) { // @13
                    ways = ways * (top - i + 1) / i; // @14
                }
                long long term = (ways % mod) * choose % mod; // @16
                if (j % 2 == 0) { // @17
                    ans = (ans + term) % mod; // @18
                } else { // @19
                    ans = (ans - term + mod) % mod; // @20
                }
            }
            choose = choose * (n - j) / (j + 1); // @23
        }
        return int(ans); // @25
    }
};
%%
int a=in.range(in.num(),1,20);
int b=in.range(in.num(),1,30);
int c=in.range(in.num(),1,50);
return s.numRollsToTarget(a, b, c);
