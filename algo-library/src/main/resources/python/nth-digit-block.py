class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findNthDigit(self, n: int) -> int:  # @5
        offset = n - 1  # @6
        width = 1  # @7
        start = 1  # @8
        while offset >= 9 * start * width:  # @9
            offset -= 9 * start * width  # @10
            start *= 10  # @11
            width += 1  # @12
        value = start + offset // width  # @14
        shift = width - 1 - (offset % width)  # @15
        for i in range(shift):  # @16
            value //= 10  # @17
        return value % 10  # @19
# %%
def solve(data, s):
    n = data.num()
    data.check(n > 0, "位置必须从 1 开始。")
    return s.findNthDigit(n)
