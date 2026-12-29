class Solution:  # @4 封装本题解法。
    def iterate(self, nested, ops):  # @5
        result = []  # @6
        levels = []  # @7
        levels.append(nested)  # @8
        index = []  # @9
        index.append(0)  # @10
        flat = []  # @11
        while levels:  # @12
            current = levels[-1]  # @13
            i = index[-1]  # @14
            if i == len(current):  # @15
                levels.pop()  # @16
                index.pop()  # @17
                continue  # @18
            index[-1] = i + 1  # @20
            if isinstance(current[i], int):  # @21
                flat.append(current[i])  # @22
            else:  # @23
                levels.append(current[i])  # @24
                index.append(0)  # @25
        pos = 0  # @28
        for cmd in ops:  # @29
            if cmd == "hasNext":  # @30
                result.append("true" if pos < len(flat) else "false")  # @31
            else:  # @32
                result.append(str(flat[pos]))  # @33
                pos += 1  # @34
        return result  # @37
# %%
def solve(data, s):
    line = data.line()
    data.check(len(line) <= 120, "输入限 120 个字符。")
    root = []
    path = [root]
    count = 0
    for token in line.replace("[", " [ ").replace("]", " ] ").split():
        if token == "[":
            path[-1].append([])
            path.append(path[-1][-1])
        elif token == "]":
            data.check(len(path) > 1, "缺左括号。")
            path.pop()
        else:
            digits = token.removeprefix("-")
            data.check(digits.isascii() and digits.isdigit() and len(digits) <= 3, "请输入整数或方括号。")
            path[-1].append(data.integer(token))
            count += 1
    data.check(len(path) == 1 and len(root) == 1 and isinstance(root[0], list), "请输入一份完整的嵌套列表。")
    ops = data.words()
    data.check(len(ops) <= 60, "操作最多 60 条。")
    for cmd in ops:
        if cmd == "next":
            count -= 1
            data.check(count >= 0, "没有可取的整数。")
        else:
            data.check(cmd == "hasNext", "只支持 next 和 hasNext。")
    return s.iterate(root[0], ops)
