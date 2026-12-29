class Solution {
public:
    int maxEvents(vector<vector<int>>& events) { // @5
        sort(events.begin(), events.end()); // @6
        priority_queue<int, vector<int>, greater<int>> ends; // @7
        int day = 0, i = 0, count = 0; // @8
        while (i < int(events.size()) || !ends.empty()) { // @9
            if (ends.empty()) { // @10
                day = events[i][0]; // @11
            }
            while (i < int(events.size()) && events[i][0] <= day) { // @13
                ends.push(events[i][1]); // @14
                i++; // @15
            }
            while (!ends.empty() && ends.top() < day) { // @17
                ends.pop(); // @18
            }
            if (!ends.empty()) { // @20
                ends.pop(); // @21
                count++; // @22
                day++; // @23
            }
        }
        return count; // @26
    }
};
%%
auto events = in.grid();
in.check(events.size() <= 32, "最多 32 场。");
for (auto& e : events) in.check(e.size() == 2 && 1 <= e[0] && e[0] <= e[1] && e[1] <= 100000, "需要起止日，范围 1 至 100000。");
return s.maxEvents(events);
