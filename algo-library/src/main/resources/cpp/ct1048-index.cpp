class Solution {
public:
    int longestSubsequence(const vector<int>& arr, int difference) { // @5
        int n = int(arr.size()); // @6
        vector<int> dp(n); // @7
        int best = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            dp[i] = 1; // @10
            for (int j = 0; j < i; ++j) { // @11
                if (arr[i] - arr[j] == difference) { // @12
                    dp[i] = max(dp[i], dp[j] + 1); // @13
                }
            }
            best = max(best, dp[i]); // @16
        }
        return best; // @18
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,-10000,10000);
int b=in.range(in.num(),-10000,10000);
return s.longestSubsequence(a, b);
