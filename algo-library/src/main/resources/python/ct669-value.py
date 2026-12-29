class Solution:  # @4 封装本题解法。
    def findKthNumber(self, m: int, n: int, k: int) -> int:  # @5
        limit = m * n  # @6
        left = 1  # @7
        right = limit  # @8
        while left < right:  # @9
            mid = left + (right - left) // 2  # @10
            count = 0  # @11
            for i in range(1, m + 1):  # @12
                add = min(n, mid // i)  # @13
                count += add  # @14
            if count >= k:  # @16
                right = mid  # @17
            else:  # @18
                left = mid + 1  # @19
        return left  # @22
# %%
def solve(data, s):
    a = data.range(data.num(),1,16)
    b = data.range(data.num(),1,16)
    c = data.range(data.num(),1,256)
    data.range(c,1,a*b)
    return s.findKthNumber(a, b, c)
