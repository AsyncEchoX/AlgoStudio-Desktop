class Solution {
public:
    int mergeStones(const vector<int>& stones, int k) { // @5
        int n = int(stones.size()); // @6
        if ((n - 1) % (k - 1) != 0) { // @7
            return -1; // @8
        }
        vector<int> prefix(n + 1); // @10
        for (int i = 0; i < n; ++i) { // @11
            prefix[i + 1] = prefix[i] + stones[i]; // @12
        }
        vector<vector<int>> dp(n, vector<int>(n)); // @14
        for (int width = 2; width <= n; ++width) { // @15
            for (int l = 0; l + width <= n; ++l) { // @16
                int r = l + width - 1; // @17
                dp[l][r] = 1000000; // @18
                for (int mid = l; mid < r; mid += k - 1) { // @19
                    int cost = dp[l][mid] + dp[mid + 1][r]; // @20
                    dp[l][r] = min(dp[l][r], cost); // @21
                }
                if ((width - 1) % (k - 1) == 0) { // @23
                    dp[l][r] += prefix[r + 1] - prefix[l]; // @24
                }
            }
        }
        return dp[0][n - 1]; // @28
    }
};
%%
auto a=in.ints();
in.range(int(a.size()),1,9);
for(int x:a) in.range(x,1,100);
return s.mergeStones(a,in.range(in.num(),2,9));
