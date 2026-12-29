class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isHappy(self, n: int) -> bool:  # @5
        slow = n  # @6
        fast = n  # @7
        while True:  # @8
            slow = self.nextNumber(slow)  # @9
            fast = self.nextNumber(fast)  # @10
            fast = self.nextNumber(fast)  # @11
            if slow == fast:  # @12
                return slow == 1  # @13

    def nextNumber(self, n: int) -> int:  # @18
        total = 0  # @19
        while n > 0:  # @20
            digitValue = n % 10  # @21
            total += digitValue * digitValue  # @22
            n = n // 10  # @23
        return total  # @25
# %%
def solve(data, s):
    n = data.num()
    data.check(1 <= n and n <= 2147483647, "n 取值为 1 至 2147483647。")
    return s.isHappy(n)
