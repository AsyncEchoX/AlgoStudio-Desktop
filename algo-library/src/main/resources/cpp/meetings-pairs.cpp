class Solution {
public:
    bool canAttendMeetings(vector<vector<int>>& intervals) { // @5
        for (int i = 0; i < int(intervals.size()); ++i) { // @6
            for (int j = i + 1; j < int(intervals.size()); ++j) { // @7
                int start = std::max(intervals[i][0], intervals[j][0]); // @8
                int end = std::min(intervals[i][1], intervals[j][1]); // @9
                if (start < end) { // @10
                    return false; // @11
                }
            }
        }
        return true; // @15
    }
};
%%
auto intervals = in.grid();
in.check(int(intervals.size()) <= 42, "会议数不能超过 42。"s);
for (const auto& slot : intervals) {
    in.check(int(slot.size()) == 2 && slot[0] < slot[1], "每场需给出起点和更大的终点。"s);
}
return s.canAttendMeetings(intervals);
