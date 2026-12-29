class Solution:  # @4 封装本题解法。
    def findNthDigit(self, n: int) -> int:  # @5
        offset = n  # @6
        if n < 10:  # @7
            return n  # @8
        offset -= 10  # @10
        start = 10  # @11
        width = 2  # @12
        while offset >= 9 * start * width:  # @13
            offset -= 9 * start * width  # @14
            start *= 10  # @15
            width += 1  # @16
        value = start + offset // width  # @18
        pos = offset % width  # @19
        return int(str(value)[pos])  # @20
# %%
def solve(data, s):
    return s.findNthDigit(data.range(data.num(),0,2147483647))
