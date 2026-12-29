class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:  # @5
        if len(intervals) == 0:  # @6
            return 0  # @7
        intervals.sort(key=lambda row: row[0])  # @9
        end = intervals[0][1]  # @10
        removed = 0  # @11
        for i in range(1, len(intervals)):  # @12
            if intervals[i][0] < end:  # @13
                removed += 1  # @14
                end = min(end, intervals[i][1])  # @15
            else:  # @16
                end = intervals[i][1]  # @17
        return removed  # @20
# %%
def solve(data, s):
    intervals = data.grid()
    for item in intervals:
        data.check(len(item) == 2 and item[0] < item[1], "每个区间必须有两个递增端点。")
    return s.eraseOverlapIntervals(intervals)
