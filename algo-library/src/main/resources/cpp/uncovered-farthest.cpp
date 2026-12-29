class Solution {
public:
    int removeCoveredIntervals(vector<vector<int>>& intervals) { // @5
        sort(intervals.begin(), intervals.end(), [](const auto& x, const auto& y) { return x[0] == y[0] ? x[1] > y[1] : x[0] < y[0]; }); // @6
        int count = 0; // @7
        int farthest = 0; // @8
        for (const auto& pair : intervals) { // @9
            if (count == 0 || pair[1] > farthest) { // @10
                count += 1; // @11
                farthest = pair[1]; // @12
            }
        }
        return count; // @15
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
