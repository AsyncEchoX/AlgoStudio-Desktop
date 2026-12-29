class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:  # @5
        intervals.sort(key=lambda row: row[0])  # @6
        for i in range(1, len(intervals)):  # @7
            if intervals[i][0] < intervals[i - 1][1]:  # @8
                return False  # @9
        return True  # @12
# %%
def solve(data, s):
    intervals = data.grid()
    data.check(len(intervals) <= 42, "会议数不能超过 42。")
    for slot in intervals:
        data.check(len(slot) == 2 and slot[0] < slot[1], "每场需给出起点和更大的终点。")
    return s.canAttendMeetings(intervals)
