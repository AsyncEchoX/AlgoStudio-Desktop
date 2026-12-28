class Solution:  # @4 把解法和辅助方法放在同一类中。
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:  # @5
        intervals.sort(key=lambda a: a[1])  # @6
        end, kept = (-2**31), 0  # @7
        for i in range(len(intervals)):  # @8
            cur = intervals[i]  # @9
            if cur[0] < end:  # @10
                continue  # @11
            end = cur[1]  # @13
            kept += 1  # @14
        return len(intervals) - kept  # @16
# %%
def solve(data, s):
    a = data.grid()
    for x in a:
        data.check(len(x) == 2 and x[0] < x[1], '每个区间应有两个端点，且起点严格小于终点')
    return s.eraseOverlapIntervals(a)
