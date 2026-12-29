import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:  # @5
        intervals.sort(key=lambda row: row[0])  # @6
        heap = []  # @7
        for meeting in intervals:  # @8
            if len(heap) > 0 and heap[0] <= meeting[0]:  # @9
                heapq.heappop(heap)  # @10
            heapq.heappush(heap, meeting[1])  # @12
        return len(heap)  # @14
# %%
def solve(data, s):
    intervals = data.grid()
    data.check(len(intervals) <= 48, "最多 48 场会议。")
    for slot in intervals:
        data.check(len(slot) == 2 and (0 <= slot[0] and slot[0] < slot[1]), "每场会议应有一对非负时间且开始早于结束。")
    return s.minMeetingRooms(intervals)
