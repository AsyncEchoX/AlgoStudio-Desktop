class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def countOfAtoms(self, formula: str) -> str:  # @5
        symbols = []  # @6
        amounts = []  # @7
        stack = []  # @8
        i = 0  # @9
        while i < len(formula):  # @10
            if formula[i] == '(':  # @11
                stack.append(len(symbols))  # @12
                i += 1  # @13
                continue  # @14
            start = i  # @16
            closing = formula[i] == ')'  # @17
            i += 1  # @18
            while i < len(formula) and ('a' <= formula[i] and formula[i] <= 'z'):  # @19
                i += 1  # @20
            end = i  # @22
            while i < len(formula) and ('0' <= formula[i] and formula[i] <= '9'):  # @23
                i += 1  # @24
            number = int(formula[end:i]) if i > end else 1  # @26
            if closing:  # @27
                pos = stack[-1]  # @28
                stack.pop()  # @29
                for j in range(pos, len(amounts)):  # @30
                    amounts[j] *= number  # @31
            else:  # @33
                symbols.append(formula[start:end])  # @34
                amounts.append(number)  # @35
        counts = {}  # @38
        names = []  # @39
        for j in range(len(symbols)):  # @40
            name = symbols[j]  # @41
            if name not in counts:  # @42
                names.append(name)  # @43
            counts[name] = counts.get(name, 0) + amounts[j]  # @45
        names.sort()  # @47
        out = []  # @48
        for name in names:  # @49
            out.extend(name)  # @50
            if counts[name] > 1:  # @51
                out.extend(str(counts[name]))  # @52
        return ''.join(out)  # @55
# %%
def solve(data, s):
    formula = data.line()
    data.check(1 <= len(formula) and len(formula) <= 48, "formula 长度应在 1 到 48 之间。")
    for symbol in formula:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    idxIn = 0
    depthIn = 0
    while idxIn < len(formula):
        if formula[idxIn] == '(':
            depthIn += 1
            idxIn += 1
            data.check(depthIn <= 5 and idxIn < len(formula) and formula[idxIn] != ')', "括号须非空且嵌套不超过五层。")
            continue
        if formula[idxIn] == ')':
            depthIn -= 1
            data.check(depthIn >= 0, "请检查左右括号是否匹配。")
            idxIn += 1
        else:
            data.check('A' <= formula[idxIn] and formula[idxIn] <= 'Z', "元素符号要以大写字母开头。")
            idxIn += 1
            while idxIn < len(formula) and ('a' <= formula[idxIn] and formula[idxIn] <= 'z'):
                idxIn += 1
        startIn = idxIn
        while idxIn < len(formula) and ('0' <= formula[idxIn] and formula[idxIn] <= '9'):
            idxIn += 1
        if idxIn > startIn:
            data.check(idxIn - startIn <= 2 and formula[startIn] != '0' and int(formula[startIn:idxIn]) >= 2, "显式倍数应为 2 至 99。")
    data.check(depthIn == 0, "请补齐右括号。")
    return s.countOfAtoms(formula)
