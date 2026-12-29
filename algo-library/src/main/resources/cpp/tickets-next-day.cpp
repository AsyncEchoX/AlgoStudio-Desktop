class Solution {
public:
    int mincostTickets(vector<int>& days, vector<int>& costs) { // @5
        vector<int> durations = vector<int>{1, 7, 30}; // @6
        int n = int(days.size()); // @7
        vector<int> dp = vector<int>(n + 1); // @8
        for (int i = n - 1; i > -1; --i) { // @9
            int best = 1000000000; // @10
            for (int kind = 0; kind < 3; ++kind) { // @11
                int until = days[i] + durations[kind]; // @12
                int j = i + 1; // @13
                while (j < n && days[j] < until) { // @14
                    j += 1; // @15
                }
                best = std::min(best, costs[kind] + dp[j]); // @17
            }
            dp[i] = best; // @19
        }
        return dp[0]; // @21
    }
};
%%
auto days = in.ints();
auto costs = in.ints();
in.check(0 <= int(days.size()) && int(days.size()) <= 32, "days 长度应在 0 到 32 之间。"s);
for (int item : days) {
    in.check(1 <= item && item <= 365, "days 每个值应在 1 至 365 之间。"s);
}
for (int z = 1; z < int(days.size()); ++z) {
    in.check(days[z - 1] < days[z], "输入需要严格递增。"s);
}
in.check(3 <= int(costs.size()) && int(costs.size()) <= 3, "costs 长度应在 3 到 3 之间。"s);
for (int item : costs) {
    in.check(1 <= item && item <= 100000, "costs 每个值应在 1 至 100000 之间。"s);
}
return s.mincostTickets(days, costs);
