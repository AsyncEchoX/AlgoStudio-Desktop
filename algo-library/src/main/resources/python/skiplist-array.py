class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def runSkiplist(self, ops: list[str]) -> list[str]:  # @5
        out = []  # @6
        ordered = []  # @7
        i = 0  # @8
        while i < len(ops):  # @9
            cmd = ops[i]  # @10
            key = int(ops[i + 1])  # @11
            i += 2  # @12
            left = 0  # @13
            right = len(ordered)  # @14
            while left < right:  # @15
                mid = (left + right) // 2  # @16
                if ordered[mid] < key:  # @17
                    left = mid + 1  # @18
                else:  # @19
                    right = mid  # @20
            if cmd == "add":  # @23
                i += 1  # @24
                ordered.insert(left, key)  # @25
            else:  # @26
                found = left < len(ordered) and ordered[left] == key  # @27
                out.append("true" if found else "false")  # @28
                if cmd == "erase" and found:  # @29
                    ordered.pop(left)  # @30
        return out  # @34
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
