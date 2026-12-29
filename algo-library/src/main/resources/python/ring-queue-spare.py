class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def simulate(self, cap: int, ops: list[str]) -> list[str]:  # @5
        length = cap + 1  # @6
        buffer = [0] * length  # @7
        head = 0  # @8
        tail = 0  # @9
        ans = []  # @10
        p = 0  # @11
        while p < len(ops):  # @12
            cmd = ops[p]  # @13
            p += 1  # @14
            emptyNow = head == tail  # @15
            fullNow = (tail + 1) % length == head  # @16
            if cmd == "enQueue":  # @17
                x = int(ops[p])  # @18
                p += 1  # @19
                if not fullNow:  # @20
                    buffer[tail] = x  # @21
                    tail = (tail + 1) % length  # @22
                ans.append("false" if fullNow else "true")  # @24
            if cmd == "deQueue":  # @26
                if not emptyNow:  # @27
                    head = (head + 1) % length  # @28
                ans.append("false" if emptyNow else "true")  # @30
            if cmd == "Front":  # @32
                ans.append("-1" if emptyNow else str(buffer[head]))  # @33
            if cmd == "Rear":  # @35
                ans.append("-1" if emptyNow else str(buffer[(tail + length - 1) % length]))  # @36
            if cmd == "isEmpty":  # @38
                ans.append("true" if emptyNow else "false")  # @39
            if cmd == "isFull":  # @41
                ans.append("true" if fullNow else "false")  # @42
        return ans  # @45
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
