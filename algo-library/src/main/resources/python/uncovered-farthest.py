class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeCoveredIntervals(self, intervals: list[list[int]]) -> int:  # @5
        intervals.sort(key=lambda x: (x[0], -x[1]))  # @6
        count = 0  # @7
        farthest = 0  # @8
        for pair in intervals:  # @9
            if count == 0 or pair[1] > farthest:  # @10
                count += 1  # @11
                farthest = pair[1]  # @12
        return count  # @15
# %%
def solve(data, s):
    intervals = data.grid()
    data.check(len(intervals) <= 36, "区间最多 36 个。")
    for iIn in range(len(intervals)):
        data.check(len(intervals[iIn]) == 2 and intervals[iIn][0] < intervals[iIn][1], "每个区间的右端应严格大于左端。")
        for jIn in range(iIn):
            data.check(intervals[iIn][0] != intervals[jIn][0] or intervals[iIn][1] != intervals[jIn][1], "请勿重复输入相同区间。")
    return s.removeCoveredIntervals(intervals)
