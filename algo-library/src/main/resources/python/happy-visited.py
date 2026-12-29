class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isHappy(self, n: int) -> bool:  # @5
        seen = set()  # @6
        while n != 1 and n not in seen:  # @7
            seen.add(n)  # @8
            n = self.nextNumber(n)  # @9
        return n == 1  # @11

    def nextNumber(self, n: int) -> int:  # @14
        total = 0  # @15
        while n > 0:  # @16
            digitValue = n % 10  # @17
            total += digitValue * digitValue  # @18
            n = n // 10  # @19
        return total  # @21
# %%
def solve(data, s):
    n = data.num()
    data.check(1 <= n and n <= 2147483647, "n 取值为 1 至 2147483647。")
    return s.isHappy(n)
