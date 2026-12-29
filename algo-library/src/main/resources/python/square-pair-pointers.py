import math  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def judgeSquareSum(self, c: int) -> bool:  # @5
        left = 0  # @6
        right = int(math.sqrt(c))  # @7
        while left <= right:  # @8
            total = left * left + right * right  # @9
            if total == c:  # @10
                return True  # @11
            if total < c:  # @13
                left += 1  # @14
            else:  # @15
                right -= 1  # @16
        return False  # @19
# %%
def solve(data, s):
    c = data.num()
    data.check(0 <= c and c <= 2147483647, "c 取值为 0 至 2147483647。")
    return s.judgeSquareSum(c)
