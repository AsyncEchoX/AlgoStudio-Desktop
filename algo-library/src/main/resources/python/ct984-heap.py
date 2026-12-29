import heapq  # @- 导入最小堆操作。


class Solution:  # @4 封装本题解法。
    def largestSumAfterKNegations(self,a,k):  # @5
        total = 0  # @6
        heap = []  # @7
        for x in a:  # @8
            heapq.heappush(heap,x)  # @9
            total += x  # @10
        for i in range(k):  # @12
            x = heapq.heappop(heap)  # @13
            total -= 2*x  # @14
            heapq.heappush(heap,-x)  # @15
        return total  # @17
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=24,"数量应为 1 至 24 项。")
    for x in a:
        data.range(x,-100,100)
    return s.largestSumAfterKNegations(a,data.range(data.num(),1,30))
