class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def countOfAtoms(self, formula: str) -> str:  # @5
        counts = {}  # @6
        names = []  # @7
        stack = []  # @8
        scale = 1  # @9
        i = len(formula)  # @10
        while i > 0:  # @11
            if formula[i - 1] == '(':  # @12
                scale = stack[-1]  # @13
                stack.pop()  # @14
                i -= 1  # @15
                continue  # @16
            end = i  # @18
            while i > 0 and ('0' <= formula[i - 1] and formula[i - 1] <= '9'):  # @19
                i -= 1  # @20
            number = int(formula[i:end]) if i < end else 1  # @22
            if formula[i - 1] == ')':  # @23
                stack.append(scale)  # @24
                scale *= number  # @25
                i -= 1  # @26
            else:  # @27
                end = i  # @28
                while 'a' <= formula[i - 1] and formula[i - 1] <= 'z':  # @29
                    i -= 1  # @30
                i -= 1  # @32
                name = formula[i:end]  # @33
                if name not in counts:  # @34
                    names.append(name)  # @35
                counts[name] = counts.get(name, 0) + scale * number  # @37
        names.sort()  # @40
        out = []  # @41
        for name in names:  # @42
            out.extend(name)  # @43
            if counts[name] > 1:  # @44
                out.extend(str(counts[name]))  # @45
        return ''.join(out)  # @48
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
