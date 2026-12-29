import heapq  # @- 用负的利润构造最大堆。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:  # @5
        n = len(profits)  # @6
        order = [0] * n  # @7
        for i in range(0, n):  # @8
            order[i] = i  # @9
        order.sort(key=lambda i: capital[i])  # @11
        heap = []  # @12
        next = 0  # @13
        for turn in range(0, k):  # @14
            while next < n and capital[order[next]] <= w:  # @15
                id = order[next]  # @16
                heapq.heappush(heap, -profits[id])  # @17
                next += 1  # @18
            if not heap:  # @20
                break  # @21
            gain = -heapq.heappop(heap)  # @23
            w += gain  # @24
        return w  # @26
# %%
def solve(data, s):
    k=data.range(data.num(),0,100)
    w=data.range(data.num(),0,1000000000)
    p=data.ints()
    data.check(len(p)>=1 and len(p)<=9,"数据尺寸无效。")
    for x in p: data.range(x,0,10000)
    c=data.ints()
    data.check(len(c)>=1 and len(c)<=9,"数据尺寸无效。")
    for x in c: data.range(x,0,1000000000)
    data.check(len(p) == len(c),"项目门槛与利润数量必须相同。")
    return s.findMaximizedCapital(k,w,p,c)
