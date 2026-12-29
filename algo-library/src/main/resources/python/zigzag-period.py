class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def convert(self, text: str, numRows: int) -> str:  # @5
        if numRows == 1 or numRows >= len(text):  # @6
            return text  # @7
        cycle = 2 * numRows - 2  # @9
        out = []  # @10
        for row in range(numRows):  # @11
            start = 0  # @12
            while start + row < len(text):  # @13
                out.append(text[start + row])  # @14
                other = start + cycle - row  # @15
                if (0 < row and row < numRows - 1) and other < len(text):  # @16
                    out.append(text[other])  # @17
                start += cycle  # @19
        return ''.join(out)  # @22
# %%
def solve(data, s):
    text = data.line()
    numRows = data.num()
    data.check(0 <= len(text) and len(text) <= 72, "text 长度应在 0 到 72 之间。")
    for symbol in text:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    data.check(1 <= numRows and numRows <= 72, "numRows 取值为 1 至 72。")
    return s.convert(text, numRows)
