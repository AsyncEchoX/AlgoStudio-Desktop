import math  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def numSquares(self, n: int) -> int:  # @5
        if n == 0:  # @6
            return 0  # @7
        root = int(math.sqrt(n))  # @9
        if root * root == n:  # @10
            return 1  # @11
        reduced = n  # @13
        while reduced % 4 == 0:  # @14
            reduced //= 4  # @15
        if reduced % 8 == 7:  # @17
            return 4  # @18
        for first in range(1, root + 1):  # @20
            remain = n - first * first  # @21
            second = int(math.sqrt(remain))  # @22
            if second * second == remain:  # @23
                return 2  # @24
        return 3  # @27
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 80, "n 取值为 0 至 80。")
    return s.numSquares(n)
