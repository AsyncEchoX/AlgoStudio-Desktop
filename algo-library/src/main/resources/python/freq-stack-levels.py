class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def frequencyStack(self, ops: list[str]) -> list[int]:  # @5
        freq = {}  # @6
        levels = []  # @7
        levels.append([])  # @8
        result = []  # @9
        p = 0  # @10
        while p < len(ops):  # @11
            if ops[p] == "push":  # @12
                value = int(ops[p + 1])  # @13
                count = freq.get(value, 0) + 1  # @14
                freq[value] = count  # @15
                if count == len(levels):  # @16
                    levels.append([])  # @17
                levels[count].append(value)  # @19
                p += 2  # @20
            else:  # @21
                top = len(levels) - 1  # @22
                value = levels[top][-1]  # @23
                levels[top].pop()  # @24
                if len(levels[top]) == 0:  # @25
                    levels.pop()  # @26
                freq[value] -= 1  # @28
                result.append(value)  # @29
                p += 1  # @30
        return result  # @33
# %%
def solve(data, s):
    ops = data.words()
    data.check(len(ops) <= 72, "最多输入 72 个指令及参数词项。")
    sizeIn = 0
    pIn = 0
    while pIn < len(ops):
        if ops[pIn] == "push":
            data.check(pIn + 1 < len(ops), "push 缺少整数。")
            valIn = data.integer(ops[pIn + 1])
            sizeIn += 1
            pIn += 2
        else:
            data.check(ops[pIn] == "pop" and sizeIn > 0, "只可对非空栈执行 pop。")
            pIn += 1
            sizeIn -= 1
    return s.frequencyStack(ops)
