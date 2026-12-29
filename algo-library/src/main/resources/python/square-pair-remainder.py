import math  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def judgeSquareSum(self, c: int) -> bool:  # @5
        a = 0  # @6
        while a * a <= c // 2:  # @7
            remain = c - a * a  # @8
            b = int(math.sqrt(remain))  # @9
            if b * b == remain:  # @10
                return True  # @11
            a += 1  # @13
        return False  # @15
# %%
def solve(data, s):
    c = data.num()
    data.check(0 <= c and c <= 2147483647, "c 取值为 0 至 2147483647。")
    return s.judgeSquareSum(c)
