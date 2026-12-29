class Solution:  # @4 封装本题解法。
    def iterate(self, nested, ops):  # @5
        result = []  # @6
        pending = []  # @7
        for i in range(len(nested) - 1, -1, -1):  # @8
            pending.append(nested[i])  # @9
        for cmd in ops:  # @11
            while pending and isinstance(pending[-1], list):  # @12
                children = pending.pop()  # @13
                for i in range(len(children) - 1, -1, -1):  # @14
                    pending.append(children[i])  # @15
            if cmd == "hasNext":  # @18
                result.append("true" if pending else "false")  # @19
            else:  # @20
                result.append(str(pending.pop()))  # @21
        return result  # @24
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
