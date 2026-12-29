import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def jobScheduling(self, starts: list[int], ends: list[int], profits: list[int]) -> int:  # @5
        n = len(starts)  # @6
        jobs = [[0] * 3 for _ in range(n)]  # @7
        for i in range(n):  # @8
            jobs[i][0] = starts[i]  # @9
            jobs[i][1] = ends[i]  # @10
            jobs[i][2] = profits[i]  # @11
        jobs.sort(key=lambda row: row[0])  # @13
        heap = []  # @14
        ready = 0  # @15
        best = 0  # @16
        for job in jobs:  # @17
            while len(heap) > 0 and heap[0][0] <= job[0]:  # @18
                ready = max(ready, heap[0][1])  # @19
                heapq.heappop(heap)  # @20
            gain = ready + job[2]  # @22
            heapq.heappush(heap, [job[1], gain])  # @23
            best = max(best, gain)  # @24
        return best  # @26
# %%
def solve(data, s):
    starts = data.ints()
    ends = data.ints()
    profits = data.ints()
    data.check(0 <= len(starts) and len(starts) <= 30, "starts 长度应在 0 到 30 之间。")
    for item in starts:
        data.check(0 <= item and item <= 1000000, "starts 每个值应在 0 至 1000000 之间。")
    data.check(0 <= len(ends) and len(ends) <= 30, "ends 长度应在 0 到 30 之间。")
    for item in ends:
        data.check(0 <= item and item <= 1000000, "ends 每个值应在 0 至 1000000 之间。")
    data.check(0 <= len(profits) and len(profits) <= 30, "profits 长度应在 0 到 30 之间。")
    for item in profits:
        data.check(0 <= item and item <= 1000000, "profits 每个值应在 0 至 1000000 之间。")
    data.check(len(starts) == len(ends) and len(ends) == len(profits), "三行需要等长。")
    for iIn in range(len(starts)):
        data.check(starts[iIn] < ends[iIn], "每份工作的结束时刻必须晚于开始时刻。")
    return s.jobScheduling(starts, ends, profits)
