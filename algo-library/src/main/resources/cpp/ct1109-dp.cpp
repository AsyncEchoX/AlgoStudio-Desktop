class Solution {
public:
    int findLongestChain(const vector<vector<int>>& pairs) { // @5
        int n = int(pairs.size()); // @6
        vector<vector<int>> a = pairs; // @7
        stable_sort(a.begin(), a.end(), [](const auto& x, const auto& y) { return x[0] < y[0]; }); // @8
        vector<int> dp(n); // @9
        int best = 0; // @10
        for (int i = 0; i < n; ++i) { // @11
            dp[i] = 1; // @12
            for (int j = 0; j < i; ++j) { // @13
                if (a[j][1] < a[i][0]) { // @14
                    dp[i] = max(dp[i], dp[j] + 1); // @15
                }
            }
            best = max(best, dp[i]); // @18
        }
        return best; // @20
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,40);
in.range(int(a[0].size()),2,2);
for(const auto& row:a) for(int v:row) in.range(v,-1000,1000);
for(auto& row:a) in.check(row[0]<row[1],"数对必须严格递增。");
return s.findLongestChain(a);
