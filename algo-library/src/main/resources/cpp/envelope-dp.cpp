class Solution {
public:
    int maxEnvelopes(vector<vector<int>>& envelopes) { // @5
        stable_sort(envelopes.begin(), envelopes.end(), [](const auto& x, const auto& y) { return x[0] < y[0]; }); // @6
        vector<int> dp = vector<int>(int(envelopes.size())); // @7
        int best = 0; // @8
        for (int i = 0; i < int(envelopes.size()); ++i) { // @9
            dp[i] = 1; // @10
            for (int j = 0; j < i; ++j) { // @11
                if (envelopes[j][0] < envelopes[i][0] && envelopes[j][1] < envelopes[i][1]) { // @12
                    dp[i] = std::max(dp[i], dp[j] + 1); // @13
                }
            }
            best = std::max(best, dp[i]); // @16
        }
        return best; // @18
    }
};
%%
auto envelopes = in.grid();
in.check(int(envelopes.size()) <= 40, "最多 40 个信封。"s);
for (const auto& entryIn : envelopes) {
    in.check(int(entryIn.size()) == 2 && (1 <= entryIn[0] && entryIn[0] <= 1000000) && (1 <= entryIn[1] && entryIn[1] <= 1000000), "每个信封需要正整数宽度和高度，各不超过一百万。"s);
}
return s.maxEnvelopes(envelopes);
