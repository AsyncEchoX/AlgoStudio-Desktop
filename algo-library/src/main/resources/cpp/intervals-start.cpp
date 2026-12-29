class Solution {
public:
    int eraseOverlapIntervals(vector<vector<int>>& intervals) { // @5
        if (int(intervals.size()) == 0) { // @6
            return 0; // @7
        }
        stable_sort(intervals.begin(), intervals.end(), [](const auto& x, const auto& y) { return x[0] < y[0]; }); // @9
        int end = intervals[0][1]; // @10
        int removed = 0; // @11
        for (int i = 1; i < int(intervals.size()); ++i) { // @12
            if (intervals[i][0] < end) { // @13
                removed += 1; // @14
                end = std::min(end, intervals[i][1]); // @15
            } else { // @16
                end = intervals[i][1]; // @17
            }
        }
        return removed; // @20
    }
};
%%
auto intervals = in.grid();
for (const auto& item : intervals) {
    in.check(int(item.size()) == 2 && item[0] < item[1], "每个区间必须有两个递增端点。"s);
}
return s.eraseOverlapIntervals(intervals);
