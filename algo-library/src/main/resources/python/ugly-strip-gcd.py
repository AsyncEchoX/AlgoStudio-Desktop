class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isUgly(self, n: int) -> bool:  # @5
        if n <= 0:  # @6
            return False  # @7
        while n > 1:  # @9
            a = n  # @10
            b = 30  # @11
            while b > 0:  # @12
                remainder = a % b  # @13
                a = b  # @14
                b = remainder  # @15
            if a == 1:  # @17
                return False  # @18
            n = n // a  # @20
        return True  # @22
# %%
def solve(data, s):
    n = data.num()
    data.check(-2147483648 <= n and n <= 2147483647, "n 取值为 -2147483648 至 2147483647。")
    return s.isUgly(n)
