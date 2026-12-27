class Solution {
public:
    int eraseOverlapIntervals(vector<vector<int>>& intervals) { // @5
        stable_sort(intervals.begin(), intervals.end(), [](const auto& a, const auto& b) { return a[1] < b[1]; }); // @6 按终点升序，同终点保持原顺序
        int end = INT_MIN, kept = 0; // @7 允许最左端为 int 范围的最小值
        for (int i = 0; i < int(intervals.size()); ++i) { // @8
            const auto& cur = intervals[i]; // @9
            if (cur[0] < end) { // @10
                continue; // @11
            }
            end = cur[1]; // @13
            ++kept; // @14
        }
        return int(intervals.size()) - kept; // @16
    }
};
%%
auto a = in.grid();
for (const auto& x : a) in.check(x.size() == 2 && x[0] < x[1], "每个区间应有两个端点，且起点严格小于终点");
return s.eraseOverlapIntervals(a);
