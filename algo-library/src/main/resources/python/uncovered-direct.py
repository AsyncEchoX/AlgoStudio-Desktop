class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeCoveredIntervals(self, intervals: list[list[int]]) -> int:  # @5
        count = 0  # @6
        for i in range(len(intervals)):  # @7
            covered = False  # @8
            for j in range(len(intervals)):  # @9
                if i != j and intervals[j][0] <= intervals[i][0] and intervals[i][1] <= intervals[j][1]:  # @10
                    covered = True  # @11
                    break  # @12
            if not covered:  # @15
                count += 1  # @16
        return count  # @19
# %%
def solve(data, s):
    intervals = data.grid()
    data.check(len(intervals) <= 36, "区间最多 36 个。")
    for iIn in range(len(intervals)):
        data.check(len(intervals[iIn]) == 2 and intervals[iIn][0] < intervals[iIn][1], "每个区间的右端应严格大于左端。")
        for jIn in range(iIn):
            data.check(intervals[iIn][0] != intervals[jIn][0] or intervals[iIn][1] != intervals[jIn][1], "请勿重复输入相同区间。")
    return s.removeCoveredIntervals(intervals)
