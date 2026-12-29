class Solution {
public:
    bool canCross(const vector<int>& stones) { // @5
        int n = int(stones.size()); // @6
        vector<vector<int>> dp(n, vector<int>(n + 2)); // @7
        dp[0][0] = 1; // @8
        for (int i = 1; i < n; ++i) { // @9
            for (int j = 0; j < i; ++j) { // @10
                int d = stones[i] - stones[j]; // @11
                if (d <= i) { // @12
                    dp[i][d] = dp[j][d - 1] | dp[j][d] | dp[j][d + 1]; // @13
                }
            }
        }
        for (int d = 1; d < n; ++d) { // @17
            if (dp[n - 1][d] == 1) { // @18
                return true; // @19
            }
        }
        return false; // @22
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),2,32);
in.check(a[0]==0,"首项必须为零。"); for(int i=1;i<int(a.size());++i) in.check(a[i]>a[i-1],"严格递增。");
return s.canCross(a);
