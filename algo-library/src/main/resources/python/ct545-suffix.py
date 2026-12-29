class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findShortestSubArray(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        degree = 0  # @7
        best = n  # @8
        for left in range(0, n):  # @9
            last = left  # @10
            hits = 1  # @11
            for right in range(left + 1, n):  # @12
                if nums[left] == nums[right]:  # @13
                    hits += 1  # @14
                    last = right  # @15
            span = last - left + 1  # @18
            if hits > degree:  # @19
                degree = hits  # @20
                best = span  # @21
            if hits == degree and span < best:  # @23
                best = span  # @24
        return best  # @27
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a), 1, 64)
    for x in a:
        data.range(x, 0, 49999)
    return s.findShortestSubArray(a)
