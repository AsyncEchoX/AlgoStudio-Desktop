class Solution {
public:
    bool canAttendMeetings(vector<vector<int>>& intervals) { // @5
        stable_sort(intervals.begin(), intervals.end(), [](const auto& x, const auto& y) { return x[0] < y[0]; }); // @6
        for (int i = 1; i < int(intervals.size()); ++i) { // @7
            if (intervals[i][0] < intervals[i - 1][1]) { // @8
                return false; // @9
            }
        }
        return true; // @12
    }
};
%%
auto intervals = in.grid();
in.check(int(intervals.size()) <= 42, "会议数不能超过 42。"s);
for (const auto& slot : intervals) {
    in.check(int(slot.size()) == 2 && slot[0] < slot[1], "每场需给出起点和更大的终点。"s);
}
return s.canAttendMeetings(intervals);
