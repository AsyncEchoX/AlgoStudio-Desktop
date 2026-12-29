class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:  # @5
        for i in range(len(intervals)):  # @6
            for j in range(i + 1, len(intervals)):  # @7
                start = max(intervals[i][0], intervals[j][0])  # @8
                end = min(intervals[i][1], intervals[j][1])  # @9
                if start < end:  # @10
                    return False  # @11
        return True  # @15
# %%
def solve(data, s):
    intervals = data.grid()
    data.check(len(intervals) <= 42, "会议数不能超过 42。")
    for slot in intervals:
        data.check(len(slot) == 2 and slot[0] < slot[1], "每场需给出起点和更大的终点。")
    return s.canAttendMeetings(intervals)
