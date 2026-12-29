class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxStack(self, ops: list[str]) -> list[int]:  # @5
        stack = []  # @6
        result = []  # @7
        p = 0  # @8
        while p < len(ops):  # @9
            cmd = ops[p]  # @10
            if cmd == "push":  # @11
                stack.append(int(ops[p + 1]))  # @12
                p += 2  # @13
                continue  # @14
            pos = len(stack) - 1  # @16
            if cmd == "peekMax" or cmd == "popMax":  # @17
                for i in range(len(stack) - 2, -1, -1):  # @18
                    if stack[i] > stack[pos]:  # @19
                        pos = i  # @20
            result.append(stack[pos])  # @24
            if cmd == "pop" or cmd == "popMax":  # @25
                stack.pop(pos)  # @26
            p += 1  # @28
        return result  # @30
# %%
def solve(data, s):
    ops = data.words()
    data.check(len(ops) <= 72, "最多给出 72 个指令及参数词项。")
    pIn = 0
    sizeIn = 0
    while pIn < len(ops):
        cmdIn = ops[pIn]
        if cmdIn == "push":
            data.check(pIn + 1 < len(ops), "push 缺少要入栈的值。")
            xIn = data.integer(ops[pIn + 1])
            sizeIn += 1
            pIn += 2
        else:
            data.check(sizeIn > 0 and (cmdIn == "pop" or cmdIn == "top" or cmdIn == "peekMax" or cmdIn == "popMax"), "请检查指令拼写和当前栈是否为空。")
            if cmdIn == "pop" or cmdIn == "popMax":
                sizeIn -= 1
            pIn += 1
    return s.maxStack(ops)
