class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findShortestSubArray(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        degree = 0  # @7
        best = n  # @8
        first = {}  # @9
        count = {}  # @10
        for i in range(0, n):  # @11
            x = nums[i]  # @12
            first.setdefault(x, i)  # @13
            count[x] = hits = count.get(x, 0) + 1  # @14
            span = i - first[x] + 1  # @15
            if hits > degree:  # @16
                degree = hits  # @17
                best = span  # @18
            if hits == degree and span < best:  # @20
                best = span  # @21
        return best  # @24
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a), 1, 64)
    for x in a:
        data.range(x, 0, 49999)
    return s.findShortestSubArray(a)
