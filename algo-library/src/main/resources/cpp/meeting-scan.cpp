class Solution {
public:
    int minMeetingRooms(vector<vector<int>>& intervals) { // @5
        int n = int(intervals.size()); // @6
        vector<int> starts = vector<int>(n); // @7
        vector<int> ends = vector<int>(n); // @8
        for (int i = 0; i < n; ++i) { // @9
            starts[i] = intervals[i][0]; // @10
            ends[i] = intervals[i][1]; // @11
        }
        sort(starts.begin(), starts.end()); // @13
        sort(ends.begin(), ends.end()); // @14
        int used = 0; // @15
        int peak = 0; // @16
        int j = 0; // @17
        for (int start : starts) { // @18
            while (j < n && ends[j] <= start) { // @19
                used -= 1; // @20
                j += 1; // @21
            }
            used += 1; // @23
            peak = std::max(peak, used); // @24
        }
        return peak; // @26
    }
};
%%
auto intervals = in.grid();
in.check(int(intervals.size()) <= 48, "最多 48 场会议。"s);
for (const auto& slot : intervals) {
    in.check(int(slot.size()) == 2 && (0 <= slot[0] && slot[0] < slot[1]), "每场会议应有一对非负时间且开始早于结束。"s);
}
return s.minMeetingRooms(intervals);
