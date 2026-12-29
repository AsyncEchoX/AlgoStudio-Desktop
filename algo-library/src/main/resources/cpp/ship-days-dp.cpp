class Solution {
public:
    int shipWithinDays(vector<int>& weights, int days) { // @5
        int n = int(weights.size()); // @6
        vector<int> prefix = vector<int>(n + 1); // @7
        vector<vector<int>> dp = vector<vector<int>>(days + 1, vector<int>(n + 1)); // @8
        for (int i = 1; i < n + 1; ++i) { // @9
            prefix[i] = prefix[i - 1] + weights[i - 1]; // @10
            dp[1][i] = prefix[i]; // @11
        }
        for (int day = 2; day < days + 1; ++day) { // @13
            for (int i = day; i < n + 1; ++i) { // @14
                int best = prefix[i]; // @15
                for (int cut = day - 1; cut < i; ++cut) { // @16
                    int last = prefix[i] - prefix[cut]; // @17
                    best = std::min(best, std::max(dp[day - 1][cut], last)); // @18
                }
                dp[day][i] = best; // @20
            }
        }
        return dp[days][n]; // @23
    }
};
%%
auto weights = in.ints();
auto days = in.num();
in.check(1 <= int(weights.size()) && int(weights.size()) <= 12, "weights 长度应在 1 到 12 之间。"s);
for (int item : weights) {
    in.check(1 <= item && item <= 1000000, "weights 每个值应在 1 至 1000000 之间。"s);
}
in.check(1 <= days && days <= int(weights.size()), "天数应在 1 与包裹数量之间。"s);
return s.shipWithinDays(weights, days);
