class Solution {
public:
    int mincostTickets(vector<int>& days, vector<int>& costs) { // @5
        deque<vector<int>> weeks = deque<vector<int>>(); // @6
        deque<vector<int>> months = deque<vector<int>>(); // @7
        int best = 0; // @8
        for (int day : days) { // @9
            while (int(weeks.size()) > 0 && weeks.front()[0] <= day) { // @10
                weeks.pop_front(); // @11
            }
            while (int(months.size()) > 0 && months.front()[0] <= day) { // @13
                months.pop_front(); // @14
            }
            weeks.push_back(vector<int>{day + 7, best + costs[1]}); // @16
            months.push_back(vector<int>{day + 30, best + costs[2]}); // @17
            best = std::min(best + costs[0], std::min(weeks.front()[1], months.front()[1])); // @18
        }
        return best; // @20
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
