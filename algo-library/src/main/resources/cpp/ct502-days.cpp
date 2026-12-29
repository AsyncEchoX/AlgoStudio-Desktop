class Solution {
public:
    int maxEvents(vector<vector<int>>& events) { // @5
        sort(events.begin(), events.end(), [](const auto& a, const auto& b) { return tie(a[1], a[0]) < tie(b[1], b[0]); }); // @6
        unordered_set<int> used; // @7
        for (const auto& event : events) { // @8
            int day = event[0]; // @9
            while (day <= event[1] && used.contains(day)) { // @10
                day++; // @11
            }
            if (day <= event[1]) { // @13
                used.insert(day); // @14
            }
        }
        return int(used.size()); // @17
    }
};
%%
auto events = in.grid();
in.check(events.size() <= 32, "最多 32 场。");
for (auto& e : events) in.check(e.size() == 2 && 1 <= e[0] && e[0] <= e[1] && e[1] <= 100000, "需要起止日，范围 1 至 100000。");
return s.maxEvents(events);
