class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeComments(self, source: list[str]) -> list[str]:  # @5
        text = "\n".join(source) + "\n"  # @6
        result = []  # @7
        line = []  # @8
        i = 0  # @9
        n = len(text)  # @10
        while i < n:  # @11
            if i + 1 < n and text[i] == '/' and text[i + 1] == '/':  # @12
                while text[i] != '\n':  # @13
                    i += 1  # @14
                if len(line) > 0:  # @16
                    result.append(''.join(line))  # @17
                    line.clear()  # @18
                i += 1  # @20
                continue  # @21
            if i + 1 < n and text[i] == '/' and text[i + 1] == '*':  # @23
                i += 2  # @24
                while i + 1 < n and not (text[i] == '*' and text[i + 1] == '/'):  # @25
                    i += 1  # @26
                if not (i + 1 < n): raise ValueError("块注释缺少结束标志。")  # @28
                i += 2  # @29
                continue  # @30
            if text[i] == '\n':  # @32
                if len(line) > 0:  # @33
                    result.append(''.join(line))  # @34
                    line.clear()  # @35
            else:  # @37
                line.append(text[i])  # @38
            i += 1  # @40
        return result  # @42
# %%
def solve(data, s):
    totalIn=data.num()
    data.check(1<=totalIn<=12,"请输入 1 至 12 行。")
    source=[data.line() for _ in range(totalIn)]
    lengthIn = 0
    for rowIn in source:
        lengthIn += len(rowIn)
        data.check(lengthIn <= 160, "所有代码行合计不超过 160 字符。")
        for cIn in rowIn:
            data.check(32 <= ord(cIn) and ord(cIn) <= 126, "请使用可显示的 ASCII 字符。")
    return s.removeComments(source)
