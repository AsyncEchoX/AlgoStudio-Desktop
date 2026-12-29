class Solution {
public:
    int kInversePairs(int n, int k) { // @5
        int mod = 1000000007; // @6
        if (k > n * (n - 1) / 2) { // @7
            return 0; // @8
        }
        vector<int> prev(k + 1); // @10
        prev[0] = 1; // @11
        for (int i = 1; i <= n; ++i) { // @12
            vector<int> next(k + 1); // @13
            int sum = 0; // @14
            for (int j = 0; j <= k; ++j) { // @15
                sum = (sum + prev[j]) % mod; // @16
                if (j >= i) { // @17
                    sum = (sum - prev[j - i] + mod) % mod; // @18
                }
                next[j] = sum; // @20
            }
            prev = next; // @22
        }
        return prev[k]; // @24
    }
};
%%
int n=in.range(in.num(),1,18);
return s.kInversePairs(n,in.range(in.num(),0,100));
