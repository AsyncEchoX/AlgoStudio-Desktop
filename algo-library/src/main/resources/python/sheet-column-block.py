class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def convertToTitle(self, columnNumber: int) -> str:  # @5
        offset = columnNumber - 1  # @6
        block = 26  # @7
        while offset >= block:  # @8
            offset -= block  # @9
            block *= 26  # @10
        out = []  # @12
        while block > 1:  # @13
            block //= 26  # @14
            digitValue = offset // block  # @15
            out.append(chr(ord('A') + digitValue))  # @16
            offset %= block  # @17
        return ''.join(out)  # @19
# %%
def solve(data, s):
    columnNumber = data.num()
    data.check(columnNumber > 0, "列编号从 1 开始。")
    return s.convertToTitle(columnNumber)
