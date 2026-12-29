class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:  # @5
        n = len(intervals)  # @6
        starts = [0] * n  # @7
        ends = [0] * n  # @8
        for i in range(n):  # @9
            starts[i] = intervals[i][0]  # @10
            ends[i] = intervals[i][1]  # @11
        starts.sort()  # @13
        ends.sort()  # @14
        used = 0  # @15
        peak = 0  # @16
        j = 0  # @17
        for start in starts:  # @18
            while j < n and ends[j] <= start:  # @19
                used -= 1  # @20
                j += 1  # @21
            used += 1  # @23
            peak = max(peak, used)  # @24
        return peak  # @26
# %%
def solve(data, s):
    intervals = data.grid()
    data.check(len(intervals) <= 48, "最多 48 场会议。")
    for slot in intervals:
        data.check(len(slot) == 2 and (0 <= slot[0] and slot[0] < slot[1]), "每场会议应有一对非负时间且开始早于结束。")
    return s.minMeetingRooms(intervals)
