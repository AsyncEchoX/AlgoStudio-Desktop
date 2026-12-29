class Solution {
public:
    long long returnWays(int n) { // @5
        vector<long long> dp = vector<long long>(10); // @6
        dp[0] = 1LL; // @7
        if (n % 2 == 1) { // @8
            return 0LL; // @9
        }
        for (int step = 0; step < n; ++step) { // @11
            vector<long long> following = vector<long long>(10); // @12
            for (int i = 0; i < 10; ++i) { // @13
                int left = (i + 9) % 10; // @14
                int right = (i + 1) % 10; // @15
                following[i] = dp[left] + dp[right]; // @16
            }
            dp = following; // @18
        }
        return dp[0]; // @20
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 50, "n 取值为 0 至 50。"s);
return s.returnWays(n);
