import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxStack(self, ops: list[str]) -> list[int]:  # @5
        n = len(ops)  # @6
        before = [0] * n  # @7
        after = [0] * n  # @8
        values = [0] * n  # @9
        live = [False] * n  # @10
        heap = []  # @11
        top = -1  # @12
        p = 0  # @13
        result = []  # @14
        while p < n:  # @15
            cmd = ops[p]  # @16
            if cmd == "push":  # @17
                x = int(ops[p + 1])  # @18
                values[p] = x  # @19
                before[p] = top  # @20
                after[p] = -1  # @21
                if top >= 0:  # @22
                    after[top] = p  # @23
                top = p  # @25
                live[p] = True  # @26
                heapq.heappush(heap, [~x, -p])  # @27
                p += 2  # @28
                continue  # @29
            node = top  # @31
            if cmd == "peekMax" or cmd == "popMax":  # @32
                while not live[-heap[0][1]]:  # @33
                    heapq.heappop(heap)  # @34
                node = -heap[0][1]  # @36
                if cmd == "popMax":  # @37
                    heapq.heappop(heap)  # @38
            result.append(values[node])  # @41
            if cmd == "pop" or cmd == "popMax":  # @42
                live[node] = False  # @43
                prev = before[node]  # @44
                nxt = after[node]  # @45
                if prev >= 0:  # @46
                    after[prev] = nxt  # @47
                if nxt >= 0:  # @49
                    before[nxt] = prev  # @50
                else:  # @51
                    top = prev  # @52
            p += 1  # @55
        return result  # @57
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
