class Solution {
public:
    int numDupDigitsAtMostN(int n) { // @5
        string digits = to_string(n); // @6
        int m = int(digits.size()); // @7
        int repeat = 1 << 10; // @8
        vector<vector<int>> dp(repeat + 1, vector<int>(2)); // @9
        dp[0][1] = 1; // @10
        for (int i = 0; i < m; ++i) { // @11
            int top = digits[i] - '0'; // @12
            vector<vector<int>> next(repeat + 1, vector<int>(2)); // @13
            for (int mask = 0; mask <= repeat; ++mask) { // @14
                for (int tight = 0; tight <= 1; ++tight) { // @15
                    int count = dp[mask][tight]; // @16
                    if (count > 0) { // @17
                        int bound = tight == 1 ? top : 9; // @18
                        for (int d = 0; d <= bound; ++d) { // @19
                            int dest = mask; // @20
                            if (mask != repeat && (mask != 0 || d != 0)) { // @21
                                int bit = 1 << d; // @22
                                dest = (mask & bit) != 0 ? repeat : mask | bit; // @23
                            }
                            int equal = tight == 1 && d == top ? 1 : 0; // @25
                            next[dest][equal] += count; // @26
                        }
                    }
                }
            }
            dp = next; // @31
        }
        return dp[repeat][0] + dp[repeat][1]; // @33
    }
};
%%
int a=in.range(in.num(),1,1000000000);
return s.numDupDigitsAtMostN(a);
