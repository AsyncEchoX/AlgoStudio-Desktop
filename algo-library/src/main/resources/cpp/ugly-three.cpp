class Solution {
public:
    int nthUglyNumber(int n) { // @5
        vector<int> dp = vector<int>(n); // @6
        dp[0] = 1; // @7
        int p2 = 0; // @8
        int p3 = 0; // @9
        int p5 = 0; // @10
        for (int i = 1; i < n; ++i) { // @11
            int a = dp[p2] * 2; // @12
            int b = dp[p3] * 3; // @13
            int c = dp[p5] * 5; // @14
            dp[i] = std::min(a, std::min(b, c)); // @15
            if (dp[i] == a) { // @16
                p2 += 1; // @17
            }
            if (dp[i] == b) { // @19
                p3 += 1; // @20
            }
            if (dp[i] == c) { // @22
                p5 += 1; // @23
            }
        }
        return dp[n - 1]; // @26
    }
};
%%
auto n = in.num();
in.check(1 <= n && n <= 180, "n 取值为 1 至 180。"s);
return s.nthUglyNumber(n);
