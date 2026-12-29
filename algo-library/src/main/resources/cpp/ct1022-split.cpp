class Solution {
public:
    int numberOfWays(int numPeople) { // @5
        int mod = 1000000007; // @6
        int pairs = numPeople / 2; // @7
        vector<long long> dp(pairs + 1); // @8
        dp[0] = 1; // @9
        for (int i = 1; i <= pairs; ++i) { // @10
            for (int left = 0; left < i; ++left) { // @11
                int right = i - 1 - left; // @12
                dp[i] = (dp[i] + dp[left] * dp[right]) % mod; // @13
            }
        }
        return int(dp[pairs]); // @16
    }
};
%%
int a=in.range(in.num(),2,160);
in.check(a%2==0,"人数必须为偶数。");
return s.numberOfWays(a);
