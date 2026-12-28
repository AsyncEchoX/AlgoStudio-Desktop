class Solution {
public:
    int lengthOfLIS(vector<int>& a) { // @5
        vector<int> dp(int(a.size())); // @6
        int best = 0; // @7
        for (int i = 0; i < int(a.size()); i++) { // @8
            dp[i] = 1; // @9
            for (int j = 0; j < i; j++) { // @10
                if (a[j] < a[i]) { // @11
                    dp[i] = max(dp[i], dp[j] + 1); // @12
                }
            }
            best = max(best, dp[i]); // @15
        }
        return best; // @17
    }
};
%%
auto nums = in.ints();
in.check(nums.size() <= 60, "最多演示 60 个值");
return s.lengthOfLIS(nums);
