class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def simulate(self, cap: int, ops: list[str]) -> list[str]:  # @5
        buffer = [0] * cap  # @6
        head = 0  # @7
        size = 0  # @8
        ans = []  # @9
        p = 0  # @10
        while p < len(ops):  # @11
            cmd = ops[p]  # @12
            p += 1  # @13
            if cmd == "enQueue":  # @14
                value = int(ops[p])  # @15
                p += 1  # @16
                canAdd = size < cap  # @17
                if canAdd:  # @18
                    tail = (head + size) % cap  # @19
                    buffer[tail] = value  # @20
                    size += 1  # @21
                ans.append("true" if canAdd else "false")  # @23
                continue  # @24
            if cmd == "deQueue":  # @26
                canTake = size > 0  # @27
                if canTake:  # @28
                    head = (head + 1) % cap  # @29
                    size -= 1  # @30
                ans.append("true" if canTake else "false")  # @32
                continue  # @33
            if cmd == "Front":  # @35
                ans.append("-1" if size == 0 else str(buffer[head]))  # @36
            if cmd == "Rear":  # @38
                ans.append("-1" if size == 0 else str(buffer[(head + size - 1) % cap]))  # @39
            if cmd == "isEmpty":  # @41
                ans.append("true" if size == 0 else "false")  # @42
            if cmd == "isFull":  # @44
                ans.append("true" if size == cap else "false")  # @45
        return ans  # @48
# %%
def solve(data, s):
    cap = data.num()
    ops = data.words()
    data.check(1 <= cap and cap <= 24, "cap 取值为 1 至 24。")
    data.check(len(ops) <= 64, "指令词元最多 64 个。")
    pIn = 0
    while pIn < len(ops):
        cmdIn = ops[pIn]
        pIn += 1
        if cmdIn == "enQueue":
            data.check(pIn < len(ops), "enQueue 后需要非负整数。")
            argIn = data.integer(ops[pIn])
            data.check(argIn >= 0, "元素应为非负整数。")
            pIn += 1
        else:
            data.check(cmdIn == "Front" or cmdIn == "Rear" or cmdIn == "deQueue" or cmdIn == "isEmpty" or cmdIn == "isFull", "请使用题面中的操作名称。")
    return s.simulate(cap, ops)
