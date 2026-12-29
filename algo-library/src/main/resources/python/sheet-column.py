class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def convertToTitle(self, columnNumber: int) -> str:  # @5
        out = []  # @6
        while columnNumber > 0:  # @7
            columnNumber -= 1  # @8
            value = columnNumber % 26  # @9
            out.append(chr(ord('A') + value))  # @10
            columnNumber //= 26  # @11
        backward = ''.join(out)  # @13
        return backward[::-1]  # @14
# %%
def solve(data, s):
    columnNumber = data.num()
    data.check(columnNumber > 0, "列编号从 1 开始。")
    return s.convertToTitle(columnNumber)
