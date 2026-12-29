import heapq  # @- 用最小堆维护待处理任务的截止日。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def avoidFlood(self, rains: list[int]) -> list[int]:  # @5
        n = len(rains)  # @6
        out = [0] * (n)  # @7
        last = {}  # @8
        next = [0] * (n)  # @9
        for i in range(n - 1, -1, -1):  # @10
            lake = rains[i]  # @11
            if lake > 0:  # @12
                next[i] = last.get(lake,n)  # @13
                last[lake] = i  # @14
        heap = []  # @17
        for i in range(0, n):  # @18
            if heap and heap[0] <= i:  # @19
                return []  # @20
            lake = rains[i]  # @22
            if lake > 0:  # @23
                out[i] = -1  # @24
                if next[i] < n:  # @25
                    heapq.heappush(heap,next[i])  # @26
            else:  # @29
                if not heap:  # @30
                    out[i] = 1  # @31
                else:  # @33
                    deadline = heapq.heappop(heap)  # @34
                    out[i] = rains[deadline]  # @35
        return out  # @39
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=24,"数据尺寸无效。")
    for x in a: data.range(x,0,1000000000)
    return s.avoidFlood(a)
