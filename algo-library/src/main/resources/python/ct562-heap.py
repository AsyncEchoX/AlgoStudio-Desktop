import heapq  # @- 使用最小堆按升序取数。
class Solution:  # @4 封装本题解法。
    def wiggleSort(self, nums: list[int]) -> None:  # @5
        heap = []  # @6
        n = len(nums)  # @7
        for x in nums:  # @8
            heapq.heappush(heap, x)  # @9
        for rank in range(n):  # @11
            dest = rank  # @12
            if rank % 2 == 1 and rank + 1 < n:  # @13
                dest += 1  # @14
            elif rank > 0 and rank % 2 == 0:  # @15
                dest -= 1  # @16
            nums[dest] = heapq.heappop(heap)  # @18
        return  # @20
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,60)
    s.wiggleSort(a)
    return a
