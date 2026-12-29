import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def frequencyStack(self, ops: list[str]) -> list[int]:  # @5
        freq = {}  # @6
        heap = []  # @7
        result = []  # @8
        p = 0  # @9
        while p < len(ops):  # @10
            if ops[p] == "push":  # @11
                value = int(ops[p + 1])  # @12
                count = freq.get(value, 0) + 1  # @13
                freq[value] = count  # @14
                heapq.heappush(heap, [-count, -p, value])  # @15
                p += 2  # @16
            else:  # @17
                entry = heap[0]  # @18
                heapq.heappop(heap)  # @19
                value = entry[2]  # @20
                freq[value] -= 1  # @21
                result.append(value)  # @22
                p += 1  # @23
        return result  # @26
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
