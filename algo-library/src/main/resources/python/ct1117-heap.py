class Solution:  # @4 封装本题解法。
    def minimumDeviation(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        import heapq; heap = []  # @7
        low = 2100000000  # @8
        for i in range(0, n):  # @9
            x = nums[i]  # @10
            if x % 2 == 1:  # @11
                x *= 2  # @12
            heapq.heappush(heap, -x)  # @14
            low = min(low, x)  # @15
        best = 2100000000  # @17
        more = True  # @18
        while more:  # @19
            high = -heapq.heappop(heap)  # @20
            best = min(best, high - low)  # @21
            more = high % 2 == 0  # @22
            if more:  # @23
                high //= 2  # @24
                low = min(low, high)  # @25
                heapq.heappush(heap, -high)  # @26
        return best  # @29
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),2,48)
    for z in a:
        data.range(z,1,1000000000)
    return s.minimumDeviation(a)
