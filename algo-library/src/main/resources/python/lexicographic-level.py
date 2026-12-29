class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findKthNumber(self, n: int, k: int) -> int:  # @5
        scale = 1  # @6
        while scale * 10 <= n:  # @7
            scale *= 10  # @8
        prefix = 0  # @10
        while scale > 0:  # @11
            first = 1 if prefix == 0 else 0  # @12
            for digitValue in range(first, 10):  # @13
                candidate = prefix * 10 + digitValue  # @14
                tail = max(0, min(scale, n - candidate * scale + 1))  # @15
                size = (scale - 1) // 9 + tail  # @16
                if k > size:  # @17
                    k -= size  # @18
                else:  # @19
                    prefix = candidate  # @20
                    k -= 1  # @21
                    break  # @22
            if k == 0:  # @25
                return prefix  # @26
            scale //= 10  # @28
        return prefix  # @30
# %%
def solve(data, s):
    n = data.num()
    k = data.num()
    data.check(1 <= n and n <= 1000000000, "n 取值为 1 至 1000000000。")
    data.check(1 <= k and k <= n, "排名必须在 1 至 n 之间。")
    return s.findKthNumber(n, k)
