class Solution {
public:
    int removeCoveredIntervals(vector<vector<int>>& intervals) { // @5
        int count = 0; // @6
        for (int i = 0; i < int(intervals.size()); ++i) { // @7
            bool covered = false; // @8
            for (int j = 0; j < int(intervals.size()); ++j) { // @9
                if (i != j && intervals[j][0] <= intervals[i][0] && intervals[i][1] <= intervals[j][1]) { // @10
                    covered = true; // @11
                    break; // @12
                }
            }
            if (!covered) { // @15
                count += 1; // @16
            }
        }
        return count; // @19
    }
};
%%
auto intervals = in.grid();
in.check(int(intervals.size()) <= 36, "区间最多 36 个。"s);
for (int iIn = 0; iIn < int(intervals.size()); ++iIn) {
    in.check(int(intervals[iIn].size()) == 2 && intervals[iIn][0] < intervals[iIn][1], "每个区间的右端应严格大于左端。"s);
    for (int jIn = 0; jIn < iIn; ++jIn) {
        in.check(intervals[iIn][0] != intervals[jIn][0] || intervals[iIn][1] != intervals[jIn][1], "请勿重复输入相同区间。"s);
    }
}
return s.removeCoveredIntervals(intervals);
