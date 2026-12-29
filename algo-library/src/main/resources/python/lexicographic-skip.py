class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findKthNumber(self, n: int, k: int) -> int:  # @5
        prefix = 1  # @6
        k -= 1  # @7
        while k > 0:  # @8
            left = prefix  # @9
            right = left + 1  # @10
            size = 0  # @11
            while left <= n:  # @12
                size += min(right, n + 1) - left  # @13
                left *= 10  # @14
                right *= 10  # @15
            if k >= size:  # @17
                prefix += 1  # @18
                k -= size  # @19
            else:  # @20
                prefix *= 10  # @21
                k -= 1  # @22
        return prefix  # @25
# %%
def solve(data, s):
    n = data.num()
    k = data.num()
    data.check(1 <= n and n <= 1000000000, "n 取值为 1 至 1000000000。")
    data.check(1 <= k and k <= n, "排名必须在 1 至 n 之间。")
    return s.findKthNumber(n, k)
