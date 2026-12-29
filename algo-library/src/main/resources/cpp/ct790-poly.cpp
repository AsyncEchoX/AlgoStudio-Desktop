class Solution {
public:
    int waysToStep(int n) { // @5
        int mod = 1000000007; // @6
        vector<long long> coef = {1, 0, 0}; // @7
        int bit = 1; // @8
        while (bit * 2 <= n) { // @9
            bit *= 2; // @10
        }
        while (bit > 0) { // @12
            int digit = (n & bit) == 0 ? 0 : 1; // @13
            vector<long long> work(6); // @14
            for (int i = 0; i < 3; ++i) { // @15
                for (int j = 0; j < 3; ++j) { // @16
                    int k = i + j + digit; // @17
                    work[k] = (work[k] + coef[i] * coef[j]) % mod; // @18
                }
            }
            for (int k = 5; k >= 3; --k) { // @21
                for (int j = k - 3; j < k; ++j) { // @22
                    work[j] = (work[j] + work[k]) % mod; // @23
                }
                work[k] = 0; // @25
            }
            for (int i = 0; i < 3; ++i) { // @27
                coef[i] = work[i]; // @28
            }
            bit /= 2; // @30
        }
        long long answer = (coef[0] + coef[1] + 2 * coef[2]) % mod; // @32
        return int(answer); // @33
    }
};
%%
int a=in.range(in.num(),1,1000000);
return s.waysToStep(a);
