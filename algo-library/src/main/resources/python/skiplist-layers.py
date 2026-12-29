class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def runSkiplist(self, ops: list[str]) -> list[str]:  # @5
        out = []  # @6
        keys = [0] * (len(ops) // 2 + 1)  # @7
        links = [[0] * (len(keys)) for _ in range(6)]  # @8
        allocated = 0  # @9
        i = 0  # @10
        while i < len(ops):  # @11
            cmd = ops[i]  # @12
            target = int(ops[i + 1])  # @13
            i += 2  # @14
            prev = [0] * 6  # @15
            pos = 0  # @16
            for level in range(5, -1, -1):  # @17
                while links[level][pos] != 0 and keys[links[level][pos]] < target:  # @18
                    pos = links[level][pos]  # @19
                prev[level] = pos  # @21
            candidate = links[0][pos]  # @23
            found = candidate != 0 and keys[candidate] == target  # @24
            if cmd == "add":  # @25
                height = int(ops[i])  # @26
                i += 1  # @27
                allocated += 1  # @28
                keys[allocated] = target  # @29
                for level in range(height):  # @30
                    pos = prev[level]  # @31
                    links[level][allocated] = links[level][pos]  # @32
                    links[level][pos] = allocated  # @33
            else:  # @35
                out.append("true" if found else "false")  # @36
                if cmd == "erase" and found:  # @37
                    for level in range(5, -1, -1):  # @38
                        pos = prev[level]  # @39
                        if links[level][pos] == candidate:  # @40
                            links[level][pos] = links[level][candidate]  # @41
        return out  # @47
# %%
def solve(data, s):
    ops = data.words()
    data.check(len(ops) <= 96, "最多 96 个词元。")
    kIn = 0
    countIn = 0
    while kIn < len(ops):
        opIn = ops[kIn]
        data.check(opIn == "add" or opIn == "search" or opIn == "erase", "需要 add、search 或 erase。")
        data.check(kIn + 1 < len(ops), "操作缺少整数值。")
        valIn = data.integer(ops[kIn + 1])
        kIn += 2
        if opIn == "add":
            data.check(kIn < len(ops), "add 后应写入值和节点高度。")
            heightIn = data.integer(ops[kIn])
            data.check(1 <= heightIn and heightIn <= 6, "高度应为 1 至 6。")
            kIn += 1
        countIn += 1
    data.check(countIn <= 32, "最多 32 次操作。")
    return s.runSkiplist(ops)
