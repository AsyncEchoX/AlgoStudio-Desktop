from heapq import heappop, heappush  # @- heappush 维护小根堆，heappop 取出当前最小项并恢复堆序。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxSlidingWindow(self, a: list[int], k: int) -> list[int]:  # @5
        pq = []  # @6
        ans = [0] * (len(a) - k + 1)  # @7
        for i in range(len(a)):  # @8
            left = i - k + 1  # @9
            heappush(pq, (-a[i], -i))  # @10
            while -pq[0][1] < left:  # @11
                heappop(pq)  # @12
            if left >= 0:  # @14
                ans[left] = a[-pq[0][1]]  # @15
        return ans  # @18
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) > 0, '数组必须非空')
    k = data.range(data.num(), 1, len(a))
    return s.maxSlidingWindow(a, k)
