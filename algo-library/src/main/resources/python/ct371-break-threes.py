class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def integerBreak(self, n: int) -> int:  # @5
        if n <= 3:  # @6
            return n - 1  # @7
        groups = n // 3  # @9
        remainder = n % 3  # @10
        product = 1  # @11
        if remainder == 1:  # @12
            groups -= 1  # @13
            product = 4  # @14
        if remainder == 2:  # @16
            product = 2  # @17
        base = 3  # @19
        while groups > 0:  # @20
            if groups % 2 == 1:  # @21
                product *= base  # @22
            groups //= 2  # @24
            if groups > 0:  # @25
                base *= base  # @26
        return product  # @29
# %%
def solve(data, s):
    n = data.num()
    data.check(2 <= n and n <= 58, "n 取值为 2 至 58。")
    return s.integerBreak(n)
