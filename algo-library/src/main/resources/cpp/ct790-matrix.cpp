class Solution {
public:
    int waysToStep(int n) { // @5
        int mod = 1000000007; // @6
        vector<long long> v = {1, 1, 2}; // @7
        vector<vector<long long>> a = {{0, 1, 0}, {0, 0, 1}, {1, 1, 1}}; // @8
        while (n > 0) { // @9
            if (n % 2 == 1) { // @10
                vector<long long> next(3); // @11
                for (int i = 0; i < 3; ++i) { // @12
                    for (int j = 0; j < 3; ++j) { // @13
                        next[i] = (next[i] + a[i][j] * v[j]) % mod; // @14
                    }
                }
                v = next; // @17
            }
            vector<vector<long long>> b(3, vector<long long>(3)); // @19
            for (int i = 0; i < 3; ++i) { // @20
                for (int j = 0; j < 3; ++j) { // @21
                    for (int k = 0; k < 3; ++k) { // @22
                        b[i][j] = (b[i][j] + a[i][k] * a[k][j]) % mod; // @23
                    }
                }
            }
            a = b; // @27
            n /= 2; // @28
        }
        return int(v[0]); // @30
    }
};
%%
int a=in.range(in.num(),1,1000000);
return s.waysToStep(a);
