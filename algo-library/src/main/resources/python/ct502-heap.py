import heapq  # @- 用最小堆优先取出截止日最早的一场。


class Solution:  # @4 封装本题解法。
    def maxEvents(self, events):  # @5
        events.sort()  # @6
        ends = []  # @7
        day = i = count = 0  # @8
        while i < len(events) or ends:  # @9
            if not ends:  # @10
                day = events[i][0]  # @11
            while i < len(events) and events[i][0] <= day:  # @13
                heapq.heappush(ends, events[i][1])  # @14
                i += 1  # @15
            while ends and ends[0] < day:  # @17
                heapq.heappop(ends)  # @18
            if ends:  # @20
                heapq.heappop(ends)  # @21
                count += 1  # @22
                day += 1  # @23
        return count  # @26
# %%
def solve(data, s):
    events = data.grid()
    data.check(len(events) <= 32, "最多 32 场。")
    for e in events:
        data.check(len(e) == 2 and 1 <= e[0] <= e[1] <= 100000, "需要起止日，范围 1 至 100000。")
    return s.maxEvents(events)
