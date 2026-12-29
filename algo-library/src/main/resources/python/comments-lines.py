class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeComments(self, source: list[str]) -> list[str]:  # @5
        result = []  # @6
        block = False  # @7
        line = []  # @8
        for row in source:  # @9
            i = 0  # @10
            while i < len(row):  # @11
                pair = i + 1 < len(row)  # @12
                if block:  # @13
                    if pair and row[i] == '*' and row[i + 1] == '/':  # @14
                        block = False  # @15
                        i += 2  # @16
                    else:  # @17
                        i += 1  # @18
                else:  # @20
                    if pair and row[i] == '/' and row[i + 1] == '/':  # @21
                        break  # @22
                    if pair and row[i] == '/' and row[i + 1] == '*':  # @24
                        block = True  # @25
                        i += 2  # @26
                    else:  # @27
                        line.append(row[i])  # @28
                        i += 1  # @29
            if not block and len(line) > 0:  # @33
                result.append(''.join(line))  # @34
                line.clear()  # @35
        if not (not block): raise ValueError("块注释缺少结束标志。")  # @38
        return result  # @39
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
