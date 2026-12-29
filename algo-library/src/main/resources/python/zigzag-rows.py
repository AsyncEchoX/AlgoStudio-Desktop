class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def convert(self, text: str, numRows: int) -> str:  # @5
        if numRows == 1 or numRows >= len(text):  # @6
            return text  # @7
        rows = []  # @9
        for i in range(numRows):  # @10
            rows.append([])  # @11
        row = 0  # @13
        direction = 1  # @14
        for ch in text:  # @15
            rows[row].append(ch)  # @16
            if row == 0:  # @17
                direction = 1  # @18
            if row == numRows - 1:  # @20
                direction = -1  # @21
            row += direction  # @23
        parts = []  # @25
        for item in rows:  # @26
            parts.append(''.join(item))  # @27
        return "".join(parts)  # @29
# %%
def solve(data, s):
    text = data.line()
    numRows = data.num()
    data.check(0 <= len(text) and len(text) <= 72, "text 长度应在 0 到 72 之间。")
    for symbol in text:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    data.check(1 <= numRows and numRows <= 72, "numRows 取值为 1 至 72。")
    return s.convert(text, numRows)
